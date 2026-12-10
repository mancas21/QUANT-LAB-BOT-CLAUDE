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

    res = Result(cfg=cfg)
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
        for cell in by_open.get(round(level, 10), []):
            if cell.state != "waiting_open" or cell.blocked_bar == bar_i:
                continue
            f = fee(cell.open_trigger, cell.qty, cfg.maker_fee_pct)
            res.fees_paid += f
            res.fills_count += 1
            equity -= f
            cell.basis = cell.open_trigger
            cell.open_fee = f
            cell.state = "waiting_close"
            dist = _trail_dist(cell.basis, bar_i, bar_i - 1) if cfg.trail_mode != "off" else None
            if dist is not None:
                sign = 1.0 if cell.mode == "long" else -1.0
                cell.stop_price = cell.basis - sign * dist
            record(ts, cell, "open", cell.open_trigger, f, 0.0, "grid-open")

    def process_close(level: float, ts: int):
        nonlocal equity
        for cell in by_close.get(round(level, 10), []):
            if cell.state != "waiting_close":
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

    def close_taker(cell: Cell, px: float, ts: int, reason: str):
        """Exit a held cell at taker (trailing-stop trigger)."""
        nonlocal equity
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
            gross = cell.signed_qty * (px - cell.basis)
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

    last_px = bars[start_idx].open
    for rel, bar in enumerate(bars[start_idx:]):
        bar_i = start_idx + rel
        res.bars_total += 1
        if cfg.lower <= bar.low and bar.high <= cfg.upper:
            res.bars_in_range += 1

        # stop bounds first — a real bot halts the instant one is touched;
        # gap-through fills at the bound (conservative, documented)
        if cfg.stop_bottom is not None and bar.low <= cfg.stop_bottom:
            res.stop_hit = (bar.ts, cfg.stop_bottom, "bottom")
            force_close(cfg.stop_bottom, bar.ts, "stop-bottom")
            last_px = cfg.stop_bottom
            break
        if cfg.stop_top is not None and bar.high >= cfg.stop_top:
            res.stop_hit = (bar.ts, cfg.stop_top, "top")
            force_close(cfg.stop_top, bar.ts, "stop-top")
            last_px = cfg.stop_top
            break

        # trailing stops set at previous closes bind during this bar
        check_trailing(bar, bar_i)

        waypoints = ([bar.open, bar.low, bar.high, bar.close] if bar.close >= bar.open
                     else [bar.open, bar.high, bar.low, bar.close])
        for a, b in zip(waypoints, waypoints[1:]):
            for lv in _leg_levels(levels, a, b):
                process_open(lv, bar.ts, bar_i)
                process_close(lv, bar.ts)

        # funding on inventory held at this bar's close
        if cfg.use_funding and bar.funding_rate != 0.0:
            net_qty = sum(c.signed_qty for c in cells if c.state == "waiting_close")
            fc = net_qty * bar.close * bar.funding_rate
            equity -= fc
            res.funding_pnl -= fc

        # ratchet trailing stops from this close (bind next bar)
        update_trailing(bar_i, bar.close)

        last_px = bar.close
        net_eq = equity + net_unrealized(bar.close)
        peak_net = max(peak_net, net_eq)
        res.max_drawdown = max(res.max_drawdown, peak_net - net_eq)

    res.final_net_qty = sum(c.signed_qty for c in cells if c.state == "waiting_close")
    res.final_unrealized = net_unrealized(last_px)
    return res
