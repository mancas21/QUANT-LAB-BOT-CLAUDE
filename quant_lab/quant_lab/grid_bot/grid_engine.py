"""
grid_engine.py — neutral-grid backtester mirroring Binance / OKX / Pionex futures grids.

Ported from the audited ALPHA grid_backtest implementation (per-cell state machine,
geometric mid sqrt(lo*hi), re-normalized notional under direction filters, net-equity
drawdown, stop-breach force-close at taker), adapted to this lab:

  * data = quant_lab CSVs (`open_time` ms + OHLCV + optional `funding_rate`)
  * every fill is recorded (fills list) so the runner can emit a trades.csv
  * perp funding on held inventory is modelled when the CSV carries it
    (signed: longs pay positive funding, shorts receive it), reported separately
  * accounting identity holds exactly at all times:
        net PnL = realized (both-leg fees deducted) + unrealized (net of open-leg fee)
                  + funding_pnl

Neutral-grid semantics (all three venues): the price range is split into cells.
Cells below the creation price are LONG mode (buy at cell lower, sell at cell upper);
cells above are SHORT mode (sell at cell upper, buy back at cell lower). Each cell
holds at most one lot and flips its resting order after filling — harvesting one
grid spacing per round trip. Grid orders rest passively → maker fee; a stop-bounds
breach force-closes everything at taker and halts, exactly like the real bots.

OHLC CAVEAT (unchanged from the audited source): bar fills use a conservative
open->low->high->close (bull) / open->high->low->close (bear) sweep. This is biased
in BOTH directions vs tick truth — it can fabricate same-bar round trips at wide
spacing and miss intrabar re-crossings at tight spacing. Treat results as a
same-convention comparison tool, never as a point estimate of live turnover, and
never size capital from bar counts alone. Queue position is also ignored (a touch
is assumed to fill). Funding is charged on inventory held at each funded bar's close.

Research only: no order code, no keys, no connectivity.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Optional

import numpy as np
import pandas as pd


# -------------------------------------------------------------------------- #
# Config & data                                                                 #
# -------------------------------------------------------------------------- #

@dataclass
class GridConfig:
    symbol: str
    lower: float
    upper: float
    num_grids: int
    grid_type: Literal["arithmetic", "geometric"] = "geometric"
    investment_usd: float = 10_000.0
    leverage: float = 3.0
    direction: Literal["neutral", "long", "short"] = "neutral"
    stop_bottom: Optional[float] = None
    stop_top: Optional[float] = None
    maker_fee_pct: float = 0.02     # % per side; grid orders rest passively
    taker_fee_pct: float = 0.05     # % per side; stop-breach force-close
    use_funding: bool = True        # charge funding_rate on held inventory
    # Trailing stop (per held cell): ratchets at each bar close, binds from the
    # next bar, exits at taker when touched intrabar (gap -> fills at the open).
    # "pct": distance = trail_pct of price; "atr": distance = trail_atr_mult * ATR(14)
    # (ATR at the previous bar's close for the initial stop, at the current close
    # for ratchet updates — always causal).
    trail_mode: Literal["off", "pct", "atr"] = "off"
    trail_pct: float = 1.0
    trail_atr_mult: float = 2.0
    # Inventory caps: max simultaneously-filled cells per side (None = unlimited).
    # Sizing for a perp grid must come from the worst case (full inventory at the
    # bound), and caps are the hard limit that keeps a trend from filling everything.
    max_long_cells: Optional[int] = None
    max_short_cells: Optional[int] = None
    # Regime gate: when ADX(14) at the previous close >= adx_gate_thresh, NEW cell
    # opens are paused (closes/stops/funding continue). 0 = off. Regime filters
    # belong before deployment: grids harvest chop and bleed in trends.
    adx_gate_thresh: float = 0.0
    # Re-centering: after N consecutive bar CLOSES outside the range, liquidate
    # inventory at taker (locks the loss — the documented failure mode, kept
    # explicit) and rebuild the same-shaped range around the current close.
    # 0 = off. Bar-close based (not per-tick) to avoid chasing.
    recenter_after_bars: int = 0
    # Kaufman efficiency-ratio gate (long buys only, causal: previous bar's ER).
    # ER near 1 = directional trend, near 0 = chop. 0 = off.
    er_gate_max: float = 0.0
    er_len: int = 20
    # Re-centering center: EMA(midline_span) at the recenter bar instead of the
    # raw close (0 = close). Mirrors the EMA-midline grid design.
    midline_span: int = 0
    # Conservative fill rule: a cell opened during bar i cannot close during
    # bar i (sells only cells held before the bar), avoiding fabricated
    # same-bar round trips from OHLC sweeps. False = audited sweep behavior.
    no_same_bar_roundtrip: bool = False
    # Extra adverse slippage (%) applied to forced exits (stop / re-center /
    # trailing-stop taker closes). 0 = fills exactly at trigger/bound.
    forced_slip_pct: float = 0.0
    # Stop behavior: 0 = halt forever (venue bot stopped). >0 = after a stop
    # force-close, stay flat that many bars, then rebuild the range around the
    # current midline/close and resume (no inventory during cooldown).
    stop_resume_cooldown_bars: int = 0

    def __post_init__(self):
        if self.upper <= self.lower:
            raise ValueError("upper must be > lower")
        if self.num_grids < 1:
            raise ValueError("num_grids must be >= 1")
        if self.leverage <= 0:
            raise ValueError("leverage must be > 0")


@dataclass
class Bar:
    ts: int                       # epoch ms
    open: float
    high: float
    low: float
    close: float
    funding_rate: float = 0.0


def load_bars_csv(path) -> list[Bar]:
    """Load a quant_lab data CSV: open_time(ms), open, high, low, close[, volume, funding_rate]."""
    df = pd.read_csv(path)
    df.columns = [str(c).strip().lower() for c in df.columns]
    tcol = next((c for c in ("open_time", "timestamp", "time") if c in df.columns), None)
    if tcol is None:
        raise ValueError(f"{path}: no time column (open_time/timestamp/time)")
    t = pd.to_numeric(df[tcol], errors="coerce")
    if t.isna().any():
        raise ValueError(f"{path}: non-numeric timestamps")
    first = float(t.iloc[0])
    if first > 1e14:                       # microseconds -> ms
        t = t // 1000
    elif first < 1e11:                     # seconds -> ms
        t = t * 1000
    df["ts"] = t.astype(np.int64)
    df = df.sort_values("ts").drop_duplicates("ts", keep="first")
    if "funding_rate" not in df.columns:
        df["funding_rate"] = 0.0
    bars = [
        Bar(ts=int(r.ts), open=float(r.open), high=float(r.high), low=float(r.low),
            close=float(r.close), funding_rate=float(r.funding_rate or 0.0))
        for r in df.itertuples(index=False)
    ]
    if not bars:
        raise ValueError(f"{path}: no bars")
    return bars


# -------------------------------------------------------------------------- #
# Grid construction                                                           #
# -------------------------------------------------------------------------- #

def build_levels(cfg: GridConfig) -> list[float]:
    n = cfg.num_grids
    if cfg.grid_type == "arithmetic":
        step = (cfg.upper - cfg.lower) / n
        return [cfg.lower + i * step for i in range(n + 1)]
    ratio = (cfg.upper / cfg.lower) ** (1.0 / n)
    return [cfg.lower * (ratio ** i) for i in range(n + 1)]


def spacing_report(cfg: GridConfig, levels: list[float]) -> dict:
    """Spacing vs round-trip cost check. A grid whose spacing does not clear
    2x maker fee (plus slippage/funding expectations) loses by construction."""
    spacings = [levels[i + 1] / levels[i] - 1.0 for i in range(len(levels) - 1)]
    min_spacing_pct = 100.0 * min(spacings) if spacings else 0.0
    rt_cost_pct = 2.0 * cfg.maker_fee_pct        # maker in %/side -> round trip %
    multiple = min_spacing_pct / rt_cost_pct if rt_cost_pct > 0 else float("inf")
    return dict(min_spacing_pct=min_spacing_pct, roundtrip_cost_pct=rt_cost_pct,
                spacing_cost_multiple=multiple, spacing_ok=multiple >= 3.0)


def worst_case_bounds(cfg: GridConfig, cells: list[Cell]) -> dict:
    """Worst-case excursion if price traverses the full range with every cell
    filled: longs bought at their lowers marked at the lower bound, shorts sold
    at their uppers marked at the upper bound. Net of both-leg maker fees.
    This — not the average position — is what leverage must be sized from."""
    def fee(px, q):
        return px * q * cfg.maker_fee_pct / 100.0
    long_loss = 0.0
    short_loss = 0.0
    for c in cells:
        if c.mode == "long":
            long_loss += c.qty * (cfg.lower - c.lower) - fee(c.lower, c.qty) - fee(cfg.lower, c.qty)
        else:
            short_loss += c.qty * (c.upper - cfg.upper) - fee(c.upper, c.qty) - fee(cfg.upper, c.qty)
    return dict(worst_long_at_lower=long_loss, worst_short_at_upper=short_loss)


@dataclass
class Cell:
    lower: float
    upper: float
    mode: Literal["long", "short"]
    state: str = "waiting_open"          # "waiting_open" | "waiting_close"
    basis: Optional[float] = None        # fill price of the held lot
    open_fee: float = 0.0
    qty: float = 0.0
    stop_price: Optional[float] = None   # trailing stop (ratchets at each close)
    blocked_bar: int = -1                # bar index until which re-open is blocked (trail-exit bar)
    open_bar: int = -1                   # bar index where the held lot opened

    @property
    def open_trigger(self) -> float:
        return self.lower if self.mode == "long" else self.upper

    @property
    def close_trigger(self) -> float:
        return self.upper if self.mode == "long" else self.lower

    @property
    def signed_qty(self) -> float:
        return self.qty if self.mode == "long" else -self.qty


def build_cells(levels: list[float], start_price: float, cfg: GridConfig) -> list[Cell]:
    n = len(levels) - 1
    modes: list[str | None] = []
    for i in range(n):
        lo, hi = levels[i], levels[i + 1]
        if hi <= start_price:
            mode = "long"
        elif lo >= start_price:
            mode = "short"
        else:
            mode = "short" if (start_price - lo) < (hi - start_price) else "long"
        if cfg.direction == "long" and mode == "short":
            modes.append(None)
        elif cfg.direction == "short" and mode == "long":
            modes.append(None)
        else:
            modes.append(mode)
    remaining = sum(1 for m in modes if m is not None)
    if remaining == 0:
        return []
    # re-normalized: investment*leverage spread over the cells that actually trade
    notional_per_cell = (cfg.investment_usd * cfg.leverage) / remaining
    cells: list[Cell] = []
    for i in range(n):
        mode = modes[i]
        if mode is None:
            continue
        lo, hi = levels[i], levels[i + 1]
        mid = math.sqrt(lo * hi) if cfg.grid_type == "geometric" else (lo + hi) / 2
        cells.append(Cell(lower=lo, upper=hi, mode=mode, qty=notional_per_cell / mid))
    return cells


# -------------------------------------------------------------------------- #
# Result                                                                        #
# -------------------------------------------------------------------------- #

@dataclass
class Result:
    cfg: GridConfig
    realized_pnl: float = 0.0            # closed cells, BOTH leg fees deducted
    funding_pnl: float = 0.0             # signed (negative = paid)
    fees_paid: float = 0.0               # every fee actually charged
    fills_count: int = 0
    round_trips: int = 0
    trail_closes: int = 0
    stop_hit: Optional[tuple[int, float, str]] = None
    max_drawdown: float = 0.0            # USD, on NET equity (realized+unrealized+funding)
    bars_in_range: int = 0
    bars_total: int = 0
    final_net_qty: float = 0.0
    final_unrealized: float = 0.0        # net of open-leg fees
    forced_cells: int = 0
    fills: list = field(default_factory=list)
    recenters: int = 0
    stops_count: int = 0
    max_gross_inventory_usd: float = 0.0   # worst inventory excursion (USD notional)
    min_net_equity: float = 0.0            # worst net PnL point (realized+unrealized+funding)
    init_lower: float = 0.0
    init_upper: float = 0.0
    final_lower: float = 0.0
    final_upper: float = 0.0

    @property
    def net_pnl(self) -> float:
        return self.realized_pnl + self.funding_pnl + self.final_unrealized

    def metrics(self, bench_ret_pct: Optional[float] = None) -> dict:
        c = self.cfg
        net = self.net_pnl
        m = dict(
            symbol=c.symbol, grid_type=c.grid_type, direction=c.direction,
            lower=c.lower, upper=c.upper, num_grids=c.num_grids,
            leverage=c.leverage, investment=c.investment_usd,
            net_pnl=net, net_ret_pct=100.0 * net / max(c.investment_usd, 1e-9),
            realized_pnl=self.realized_pnl, funding_pnl=self.funding_pnl,
            unrealized=self.final_unrealized, fees_paid=self.fees_paid,
            fills=self.fills_count, round_trips=self.round_trips,
            trail_closes=self.trail_closes,
            max_dd_usd=self.max_drawdown,
            max_dd_pct_of_margin=100.0 * self.max_drawdown / max(c.investment_usd, 1e-9),
            bars_total=self.bars_total, bars_in_range=self.bars_in_range,
            pct_in_range=100.0 * self.bars_in_range / max(self.bars_total, 1),
            final_net_qty=self.final_net_qty, stopped=bool(self.stop_hit),
            recenters=self.recenters, stops_count=self.stops_count,
            max_gross_inventory_usd=self.max_gross_inventory_usd,
            min_net_equity=self.min_net_equity,
            init_lower=self.init_lower, init_upper=self.init_upper,
            final_lower=self.final_lower, final_upper=self.final_upper,
            stop_info=(f"{self.stop_hit[2]}@{self.stop_hit[1]:.6g} ts={self.stop_hit[0]}"
                       if self.stop_hit else ""),
        )
        if bench_ret_pct is not None:
            m["bench_ret_pct"] = bench_ret_pct
            m["excess_vs_bh_pct"] = m["net_ret_pct"] - bench_ret_pct
        return m


# -------------------------------------------------------------------------- #
# Simulation (OHLC path)                                                      #
# -------------------------------------------------------------------------- #

def _leg_levels(levels: list[float], a: float, b: float) -> list[float]:
    lo, hi = min(a, b), max(a, b)
    hit = [lv for lv in levels if lo <= lv <= hi]
    return sorted(hit) if b >= a else sorted(hit, reverse=True)


def _atr_series(bars: list[Bar], n: int = 14) -> np.ndarray:
    """Wilder ATR over the full bar list (causal: value[i] uses bars <= i)."""
    h = np.array([b.high for b in bars], dtype=float)
    l = np.array([b.low for b in bars], dtype=float)
    c = np.array([b.close for b in bars], dtype=float)
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(np.maximum(h - l, np.abs(h - pc)), np.abs(l - pc))
    return pd.Series(tr).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean().to_numpy()


def _adx_series(bars: list[Bar], n: int = 14) -> np.ndarray:
    """Wilder ADX over the full bar list (causal). NaN until warmed up."""
    h = pd.Series([b.high for b in bars], dtype=float)
    l = pd.Series([b.low for b in bars], dtype=float)
    c = pd.Series([b.close for b in bars], dtype=float)
    up = h.diff()
    dn = -l.diff()
    plus_dm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0))
    minus_dm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0))
    pc = c.shift(1)
    tr = pd.concat([(h - l), (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)
    atr_ = tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    pdm = plus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    mdm = minus_dm.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    pdi = 100.0 * pdm / atr_
    mdi = 100.0 * mdm / atr_
    dx = 100.0 * (pdi - mdi).abs() / (pdi + mdi).replace(0.0, np.nan)
    return dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean().to_numpy()


def _ema_series(bars: list[Bar], span: int) -> np.ndarray:
    c = pd.Series([b.close for b in bars], dtype=float)
    return c.ewm(span=span, adjust=False).mean().to_numpy()


def _er_series(bars: list[Bar], n: int) -> np.ndarray:
    """Kaufman efficiency ratio (causal): |change over n| / sum|1-bar changes|.
    Near 1 = directional trend, near 0 = chop. NaN until n bars."""
    c = pd.Series([b.close for b in bars], dtype=float)
    num = c.diff(n).abs()
    den = c.diff().abs().rolling(n).sum()
    return (num / den.replace(0.0, np.nan)).to_numpy()


def run_backtest(cfg: GridConfig, bars: list[Bar], start_idx: int = 0) -> Result:
    if not bars:
        raise ValueError("no bars given")
    if not (0 <= start_idx < len(bars)):
        raise ValueError("start_idx out of range")

    levels = build_levels(cfg)
    start_price = bars[start_idx].open
    cells = build_cells(levels, start_price, cfg)
    by_open: dict[float, list[Cell]] = {}
    by_close: dict[float, list[Cell]] = {}
    for cell in cells:
        by_open.setdefault(round(cell.open_trigger, 10), []).append(cell)
        by_close.setdefault(round(cell.close_trigger, 10), []).append(cell)

    atr = _atr_series(bars, 14) if cfg.trail_mode == "atr" else None
    adx = _adx_series(bars, 14) if cfg.adx_gate_thresh > 0 else None
    er = _er_series(bars, cfg.er_len) if cfg.er_gate_max > 0 else None
    ema_mid = _ema_series(bars, cfg.midline_span) if cfg.midline_span > 0 else None

    cur_lower, cur_upper = cfg.lower, cfg.upper
    stop_bottom, stop_top = cfg.stop_bottom, cfg.stop_top
    outside_streak = 0

    res = Result(cfg=cfg, init_lower=cfg.lower, init_upper=cfg.upper)
    equity = 0.0            # realized cash PnL incl. all fees + funding, excl. unrealized
    peak_net = 0.0

    def fee(px: float, qty: float, rate_pct: float) -> float:
        return px * qty * rate_pct / 100.0

    def record(ts, cell, action, px, f, gross, reason):
        res.fills.append(dict(
            ts=int(ts), symbol=cfg.symbol, cell_mode=cell.mode, action=action,
            level=px, qty=cell.qty, signed_qty=cell.signed_qty if action == "open" else -cell.signed_qty,
            fee=f, gross=gross, reason=reason,
        ))

    def _trail_dist(price: float, bar_i: int, atr_idx: int):
        """Trailing distance at a known bar. atr_idx = bar whose close is known
        (bar_i-1 for the initial stop at fill time, bar_i for close updates)."""
        if cfg.trail_mode == "pct":
            return price * cfg.trail_pct / 100.0
        if cfg.trail_mode == "atr" and atr is not None and 0 <= atr_idx < len(atr):
            a = atr[atr_idx]
            if np.isfinite(a) and a > 0:
                return cfg.trail_atr_mult * float(a)
        return None

    def process_open(level: float, ts: int, bar_i: int):
        nonlocal equity
        # regime gate: ADX known at previous close blocks NEW opens only
        if adx is not None and bar_i > 0:
            a_prev = adx[bar_i - 1]
            if np.isfinite(a_prev) and a_prev >= cfg.adx_gate_thresh:
                return
        # ER gate (buys only, causal: previous bar's ER). Sells/shorts unaffected.
        er_block_buys = False
        if er is not None and bar_i > 0 and np.isfinite(er[bar_i - 1]):
            er_block_buys = er[bar_i - 1] >= cfg.er_gate_max
        for cell in by_open.get(round(level, 10), []):
            if cell.state != "waiting_open" or cell.blocked_bar == bar_i:
                continue
            if er_block_buys and cell.mode == "long":
                continue
            cap = cfg.max_long_cells if cell.mode == "long" else cfg.max_short_cells
            if cap is not None:
                held = sum(1 for c in cells if c.state == "waiting_close" and c.mode == cell.mode)
                if held >= cap:
                    continue
            f = fee(cell.open_trigger, cell.qty, cfg.maker_fee_pct)
            res.fees_paid += f
            res.fills_count += 1
            equity -= f
            cell.basis = cell.open_trigger
            cell.open_fee = f
            cell.open_bar = bar_i
            cell.state = "waiting_close"
            dist = _trail_dist(cell.basis, bar_i, bar_i - 1) if cfg.trail_mode != "off" else None
            if dist is not None:
                sign = 1.0 if cell.mode == "long" else -1.0
                cell.stop_price = cell.basis - sign * dist
            record(ts, cell, "open", cell.open_trigger, f, 0.0, "grid-open")

    def process_close(level: float, ts: int, bar_i: int):
        nonlocal equity
        for cell in by_close.get(round(level, 10), []):
            if cell.state != "waiting_close":
                continue
            if cfg.no_same_bar_roundtrip and cell.open_bar == bar_i:
                continue
            px = cell.close_trigger
            basis = cell.basis if cell.basis is not None else cell.open_trigger
            gross = cell.signed_qty * (px - basis)
            f = fee(px, cell.qty, cfg.maker_fee_pct)
            res.fees_paid += f
            res.fills_count += 1
            res.round_trips += 1
            res.realized_pnl += gross - cell.open_fee - f
            equity += gross - f
            record(ts, cell, "close", px, f, gross, "grid-close")
            cell.state = "waiting_open"
            cell.basis = None
            cell.open_fee = 0.0
            cell.stop_price = None

    def _forced_px(cell: Cell, px: float) -> float:
        """Forced-exit price after extra adverse slippage (long sells slip down,
        short buy-backs slip up)."""
        s = cfg.forced_slip_pct / 100.0
        return px * (1 - s) if cell.mode == "long" else px * (1 + s)

    def close_taker(cell: Cell, px: float, ts: int, reason: str):
        """Exit a held cell at taker (trailing-stop / re-center trigger)."""
        nonlocal equity
        px = _forced_px(cell, px)
        basis = cell.basis if cell.basis is not None else cell.open_trigger
        gross = cell.signed_qty * (px - basis)
        f = fee(px, cell.qty, cfg.taker_fee_pct)
        res.fees_paid += f
        res.fills_count += 1
        res.realized_pnl += gross - cell.open_fee - f
        equity += gross - f
        record(ts, cell, "close", px, f, gross, reason)
        cell.state = "waiting_open"
        cell.basis = None
        cell.open_fee = 0.0
        cell.stop_price = None

    def force_close(px: float, ts: int, reason: str):
        nonlocal equity
        n = 0
        for cell in cells:
            if cell.state != "waiting_close" or cell.basis is None:
                continue
            fpx = _forced_px(cell, px)
            gross = cell.signed_qty * (fpx - cell.basis)
            f = fee(fpx, cell.qty, cfg.taker_fee_pct)
            res.fees_paid += f
            res.fills_count += 1
            res.realized_pnl += gross - cell.open_fee - f
            equity += gross - f
            record(ts, cell, "close", fpx, f, gross, reason)
            cell.state = "waiting_open"
            cell.basis = None
            cell.open_fee = 0.0
            cell.stop_price = None
            n += 1
        res.forced_cells = n

    def check_trailing(bar: Bar, bar_i: int):
        """Intrabar trailing-stop checks for stops set at/before the last close.
        Gap through the stop fills at the open; otherwise at the stop level.
        A trail-closed cell cannot re-open during this same bar."""
        if cfg.trail_mode == "off":
            return
        for cell in cells:
            if cell.state != "waiting_close" or cell.stop_price is None:
                continue
            sp = cell.stop_price
            if cell.mode == "long":
                if bar.open <= sp:
                    px = bar.open
                elif bar.low <= sp:
                    px = sp
                else:
                    continue
            else:
                if bar.open >= sp:
                    px = bar.open
                elif bar.high >= sp:
                    px = sp
                else:
                    continue
            close_taker(cell, px, bar.ts, "trailing-stop")
            cell.blocked_bar = bar_i
            res.trail_closes += 1
            res.round_trips += 1

    def update_trailing(bar_i: int, close_px: float):
        """Ratchet stops from this bar's close (binds from the next bar)."""
        if cfg.trail_mode == "off":
            return
        dist = _trail_dist(close_px, bar_i, bar_i)
        if dist is None:
            return
        for cell in cells:
            if cell.state != "waiting_close":
                continue
            if cell.mode == "long":
                new = close_px - dist
                cell.stop_price = new if cell.stop_price is None else max(cell.stop_price, new)
            else:
                new = close_px + dist
                cell.stop_price = new if cell.stop_price is None else min(cell.stop_price, new)

    def net_unrealized(px: float) -> float:
        return sum(c.signed_qty * (px - c.basis) - c.open_fee
                   for c in cells if c.state == "waiting_close")

    def _track(bar: Bar):
        nonlocal peak_net
        net_eq = equity + net_unrealized(bar.close)
        peak_net = max(peak_net, net_eq)
        res.max_drawdown = max(res.max_drawdown, peak_net - net_eq)
        res.min_net_equity = min(res.min_net_equity, net_eq)
        gross_inv = sum(c.qty * bar.close for c in cells if c.state == "waiting_close")
        res.max_gross_inventory_usd = max(res.max_gross_inventory_usd, gross_inv)

    def rebuild_around(center: float):
        """Rebuild the same-shaped range around `center`; stops shift with it.
        Inventory must already be flat (caller liquidates first)."""
        nonlocal levels, cells, by_open, by_close, cur_lower, cur_upper
        nonlocal stop_bottom, stop_top, outside_streak
        if cfg.grid_type == "geometric":
            ratio = cur_upper / cur_lower
            new_lower = center / math.sqrt(ratio)
            new_upper = center * math.sqrt(ratio)
        else:
            width = cur_upper - cur_lower
            new_lower = max(center - width / 2.0, 1e-9)
            new_upper = new_lower + width
        if stop_bottom is not None:
            stop_bottom *= new_lower / cur_lower
        if stop_top is not None:
            stop_top *= new_upper / cur_upper
        cur_lower, cur_upper = new_lower, new_upper
        if cfg.grid_type == "arithmetic":
            step = (cur_upper - cur_lower) / cfg.num_grids
            levels = [cur_lower + i * step for i in range(cfg.num_grids + 1)]
        else:
            ratio = (cur_upper / cur_lower) ** (1.0 / cfg.num_grids)
            levels = [cur_lower * (ratio ** i) for i in range(cfg.num_grids + 1)]
        cells = build_cells(levels, center, cfg)
        by_open, by_close = {}, {}
        for cell in cells:
            by_open.setdefault(round(cell.open_trigger, 10), []).append(cell)
            by_close.setdefault(round(cell.close_trigger, 10), []).append(cell)
        outside_streak = 0

    last_px = bars[start_idx].open
    cooldown_left = 0
    rebuild_pending = False
    for rel, bar in enumerate(bars[start_idx:]):
        bar_i = start_idx + rel
        res.bars_total += 1
        if cur_lower <= bar.low and bar.high <= cur_upper:
            res.bars_in_range += 1

        # post-stop cooldown: flat bars, then rebuild around the prior center
        if rebuild_pending:
            if cooldown_left > 0:
                cooldown_left -= 1
            if cooldown_left > 0:
                last_px = bar.close
                _track(bar)
                continue
            center = (float(ema_mid[bar_i - 1]) if ema_mid is not None and bar_i > 0
                      and np.isfinite(ema_mid[bar_i - 1]) else bars[bar_i - 1].close)
            rebuild_around(center)
            rebuild_pending = False

        # stop bounds first — a real bot liquidates the instant one is touched;
        # gap-through fills at the bound (conservative, documented)
        hit = None
        if stop_bottom is not None and bar.low <= stop_bottom:
            hit = ("bottom", stop_bottom)
        elif stop_top is not None and bar.high >= stop_top:
            hit = ("top", stop_top)
        if hit is not None:
            if res.stop_hit is None:
                res.stop_hit = (bar.ts, hit[1], hit[0])
            force_close(hit[1], bar.ts, f"stop-{hit[0]}")
            res.stops_count += 1
            last_px = hit[1]
            if cfg.stop_resume_cooldown_bars > 0:
                cooldown_left = cfg.stop_resume_cooldown_bars
                rebuild_pending = True
                _track(bar)
                continue
            break

        # trailing stops set at previous closes bind during this bar
        check_trailing(bar, bar_i)

        waypoints = ([bar.open, bar.low, bar.high, bar.close] if bar.close >= bar.open
                     else [bar.open, bar.high, bar.low, bar.close])
        for a, b in zip(waypoints, waypoints[1:]):
            for lv in _leg_levels(levels, a, b):
                process_open(lv, bar.ts, bar_i)
                process_close(lv, bar.ts, bar_i)

        # funding on inventory held at this bar's close
        if cfg.use_funding and bar.funding_rate != 0.0:
            net_qty = sum(c.signed_qty for c in cells if c.state == "waiting_close")
            fc = net_qty * bar.close * bar.funding_rate
            equity -= fc
            res.funding_pnl -= fc

        # ratchet trailing stops from this close (bind next bar)
        update_trailing(bar_i, bar.close)

        # re-centering: N consecutive closes outside the range -> liquidate at
        # taker (loss locked in, documented) and rebuild the same-shaped range
        # around the current close. Bar-close based, never per-tick.
        if bar.close < cur_lower or bar.close > cur_upper:
            outside_streak += 1
        else:
            outside_streak = 0
        if cfg.recenter_after_bars > 0 and outside_streak >= cfg.recenter_after_bars:
            for cell in list(cells):
                if cell.state == "waiting_close":
                    close_taker(cell, bar.close, bar.ts, "recenter")
                    res.round_trips += 1
            res.recenters += 1
            center = (float(ema_mid[bar_i]) if ema_mid is not None
                      and np.isfinite(ema_mid[bar_i]) else bar.close)
            rebuild_around(center)

        last_px = bar.close
        _track(bar)

    res.final_net_qty = sum(c.signed_qty for c in cells if c.state == "waiting_close")
    res.final_unrealized = net_unrealized(last_px)
    res.final_lower, res.final_upper = cur_lower, cur_upper
    return res
