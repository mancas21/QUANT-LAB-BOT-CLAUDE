"""
run_grid.py — run a neutral futures grid (Binance/OKX/Pionex mirror) on lab data.

Reads a quant_lab CSV (`../data/<SYMBOL>_<TF>.csv`) and simulates the grid with
grid_engine.py. Two ways to set the range, mirroring the exchanges' creation screens:

  * AUTO (default): like the venues' "auto-fill suggested parameters" — the range is
    the low/high of the first `--lookback-days` of bars, padded by `--pad-pct` on each
    side. The bot is "created" at the close of that window, so the range uses ONLY
    data available at creation time (no look-ahead). Simulation starts there.
  * MANUAL: pass `--lower/--upper`; the bot is created at the first bar's open and
    GRIDS the given range over the whole file.

Stops: `--stop-buffer-pct 5` places stop bounds 5% outside the range (Binance-style
stop-loss triggers); a breach force-closes at taker and halts. 0 = no stops.

Examples:
    python run_grid.py --symbol BTCUSDT --tf 1h  --preset binance --out results_grid/BTC_1h
    python run_grid.py --symbol SOLUSDT --tf 5m  --preset okx --grids 100 --type arithmetic \
        --lower 60 --upper 120 --stop-buffer-pct 5 --out results_grid/SOL_5m_manual

Outputs in --out: report.md, results.csv (one row), trades.csv (every fill).
Research only: no orders, no keys.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from grid_engine import (GridConfig, _atr_series, _ema_series, build_cells,  # noqa: E402
                         build_levels, load_bars_csv, run_backtest, spacing_report,
                         worst_case_bounds)
from presets import get_preset  # noqa: E402


def fmt_pct(x):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:+.2f}%"


def suggest_range(bars, lookback_bars: int, pad_pct: float):
    """Auto range from the creation lookback window only (causal)."""
    win = bars[:lookback_bars]
    lo = min(b.low for b in win)
    hi = max(b.high for b in win)
    f = pad_pct / 100.0
    return lo / (1.0 + f), hi * (1.0 + f), lookback_bars


def suggest_range_atr(bars, lookback_bars: int, k: float, midline_span: int = 0):
    """Volatility-scaled auto range: center +/- k*ATR14 (causal).

    Center is the creation close, or EMA(midline_span) at creation when a
    midline span is given (EMA-midline grid design). Uses only data up to
    the last lookback bar — nothing from the simulated future.
    """
    import numpy as np
    a = float(_atr_series(bars, 14)[lookback_bars - 1])
    if not np.isfinite(a) or a <= 0:
        raise SystemExit("ATR14 unavailable at creation (lookback too short?)")
    if midline_span > 0:
        px = float(_ema_series(bars, midline_span)[lookback_bars - 1])
    else:
        px = bars[lookback_bars - 1].close
    return px - k * a, px + k * a, lookback_bars, a


def bars_per_day(bars) -> float:
    diffs = np.diff([b.ts for b in bars[:2000]])
    step = float(np.median(diffs)) if len(diffs) else 3_600_000.0
    return 86_400_000.0 / step if step > 0 else 24.0


def buy_and_hold_ret(bars, start_idx: int, investment: float) -> float:
    px0, px1 = bars[start_idx].open, bars[-1].close
    return 100.0 * (px1 / px0 - 1.0)


def main():
    ap = argparse.ArgumentParser(description="Neutral futures grid backtest (Binance/OKX/Pionex mirror)")
    ap.add_argument("--symbol", default="BTCUSDT")
    ap.add_argument("--tf", default="1h")
    ap.add_argument("--data", default=str(HERE.parent / "data"))
    ap.add_argument("--preset", default="binance", choices=["binance", "okx", "pionex"])
    ap.add_argument("--direction", default="neutral", choices=["neutral", "long", "short"])
    ap.add_argument("--lower", type=float, default=None)
    ap.add_argument("--upper", type=float, default=None)
    ap.add_argument("--grids", type=int, default=60)
    ap.add_argument("--type", default=None, choices=["arithmetic", "geometric"])
    ap.add_argument("--investment", type=float, default=10_000.0)
    ap.add_argument("--leverage", type=float, default=None)
    ap.add_argument("--range-mode", default="window", choices=["window", "atr"],
                    help="auto range: window low/high or ATR-scaled (creation close +/- k*ATR)")
    ap.add_argument("--range-k", type=float, default=20.0, help="ATR multiple for half-range (atr mode)")
    ap.add_argument("--stop-mode", default="pct", choices=["pct", "atr"],
                    help="stop bounds: %% outside range, or X ATR outside (atr needs auto range)")
    ap.add_argument("--stop-atr-mult", type=float, default=5.0, help="ATR multiple outside range (atr stops)")
    ap.add_argument("--stop-buffer-pct", type=float, default=5.0,
                    help="% outside the range for stop bounds (0 = none)")
    ap.add_argument("--max-long-cells", type=int, default=0, help="cap filled long cells (0 = unlimited)")
    ap.add_argument("--max-short-cells", type=int, default=0, help="cap filled short cells (0 = unlimited)")
    ap.add_argument("--adx-gate", type=float, default=0.0,
                    help="pause NEW opens while ADX14 >= this (0 = off; venues suggest 20-25)")
    ap.add_argument("--recenter-after-bars", type=int, default=0,
                    help="re-center range after N consecutive closes outside (0 = off)")
    ap.add_argument("--er-gate", type=float, default=0.0,
                    help="Kaufman ER gate: pause new LONG opens while ER(prev bar) >= this (0 = off)")
    ap.add_argument("--midline-span", type=int, default=0,
                    help="EMA span centering ATR range/re-centers (0 = raw close)")
    ap.add_argument("--no-same-bar-roundtrip", action="store_true",
                    help="cells opened this bar cannot close this bar (conservative fills)")
    ap.add_argument("--forced-slip-pct", type=float, default=0.0,
                    help="extra adverse slippage %% on forced exits (stop/re-center/trailing)")
    ap.add_argument("--stop-resume-cooldown-bars", type=int, default=0,
                    help="after a stop: flat N bars then rebuild+resume (0 = halt forever)")
    ap.add_argument("--lookback-days", type=float, default=30.0,
                    help="auto-range creation window in days (ignored with manual range)")
    ap.add_argument("--pad-pct", type=float, default=1.0, help="auto-range padding %% per side")
    ap.add_argument("--trail-mode", default="off", choices=["off", "pct", "atr"],
                    help="per-cell trailing stop: off | pct (%% of price) | atr (x ATR14)")
    ap.add_argument("--trail-pct", type=float, default=1.0, help="trailing distance %% (pct mode)")
    ap.add_argument("--trail-atr-mult", type=float, default=2.0, help="trailing distance x ATR14 (atr mode)")
    ap.add_argument("--no-funding", action="store_true", help="disable perp funding modelling")
    ap.add_argument("--out", default=str(HERE / "results_grid" / "run"))
    a = ap.parse_args()

    preset = get_preset(a.preset)
    path = Path(a.data) / f"{a.symbol}_{a.tf}.csv"
    if not path.exists():
        raise SystemExit(f"missing data file: {path}")
    bars = load_bars_csv(path)
    bpd = bars_per_day(bars)

    if (a.lower is None) != (a.upper is None):
        raise SystemExit("--lower and --upper must be given together")
    creation_atr = None
    if a.lower is not None:
        lower, upper, start_idx, mode = a.lower, a.upper, 0, "MANUAL"
        if a.stop_mode == "atr":
            raise SystemExit("--stop-mode atr needs auto range (creation ATR); use --stop-mode pct with manual range")
    else:
        lb = max(10, int(round(a.lookback_days * bpd)))
        if len(bars) <= lb:
            raise SystemExit(f"not enough bars ({len(bars)}) for {a.lookback_days}d lookback ({lb} bars)")
        if a.range_mode == "atr":
            lower, upper, start_idx, creation_atr = suggest_range_atr(bars, lb, a.range_k, a.midline_span)
            _ctr = "EMA%d" % a.midline_span if a.midline_span > 0 else "close"
            mode = f"AUTO-ATR ({a.lookback_days:g}d lookback, center={_ctr}, ±{a.range_k:g}xATR14={creation_atr:.4g})"
        else:
            lower, upper, start_idx = suggest_range(bars, lb, a.pad_pct)
            mode = f"AUTO ({a.lookback_days:g}d lookback, ±{a.pad_pct:g}% pad)"
            creation_atr = float(_atr_series(bars, 14)[lb - 1])
            if not (creation_atr > 0):
                creation_atr = None

    if a.stop_mode == "atr":
        if creation_atr is None:
            raise SystemExit("creation ATR unavailable for atr stops")
        stop_bottom = lower - a.stop_atr_mult * creation_atr
        stop_top = upper + a.stop_atr_mult * creation_atr
    else:
        stop_bottom = lower * (1 - a.stop_buffer_pct / 100.0) if a.stop_buffer_pct > 0 else None
        stop_top = upper * (1 + a.stop_buffer_pct / 100.0) if a.stop_buffer_pct > 0 else None
    cfg = GridConfig(
        symbol=a.symbol, lower=lower, upper=upper, num_grids=a.grids,
        grid_type=a.type or preset.default_grid_type,
        investment_usd=a.investment,
        leverage=a.leverage if a.leverage is not None else preset.default_leverage,
        direction=a.direction,
        stop_bottom=stop_bottom, stop_top=stop_top,
        maker_fee_pct=preset.maker_fee_pct, taker_fee_pct=preset.taker_fee_pct,
        use_funding=not a.no_funding,
        trail_mode=a.trail_mode, trail_pct=a.trail_pct, trail_atr_mult=a.trail_atr_mult,
        max_long_cells=a.max_long_cells or None, max_short_cells=a.max_short_cells or None,
        adx_gate_thresh=a.adx_gate, recenter_after_bars=a.recenter_after_bars,
        er_gate_max=a.er_gate, midline_span=a.midline_span,
        no_same_bar_roundtrip=a.no_same_bar_roundtrip,
        forced_slip_pct=a.forced_slip_pct,
        stop_resume_cooldown_bars=a.stop_resume_cooldown_bars,
    )
    spacing = spacing_report(cfg, build_levels(cfg))
    worst = worst_case_bounds(cfg, build_cells(build_levels(cfg), bars[start_idx].open, cfg))
    res = run_backtest(cfg, bars, start_idx=start_idx)
    bench = buy_and_hold_ret(bars, start_idx, a.investment)
    m = res.metrics(bench_ret_pct=bench)

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([m]).to_csv(out / "results.csv", index=False)
    if res.fills:
        pd.DataFrame(res.fills).to_csv(out / "trades.csv", index=False)

    start_ts = pd.Timestamp(bars[start_idx].ts, unit="ms", tz="UTC")
    end_ts = pd.Timestamp(bars[min(start_idx + res.bars_total, len(bars)) - 1].ts, unit="ms", tz="UTC")
    funding_note = ("funding modelled from CSV" if cfg.use_funding else "funding DISABLED")
    lines = [
        f"# Neutral Grid Report — {a.symbol} {a.tf} ({preset.display})", "",
        f"Range mode: {mode} · Creation: {start_ts} @ {bars[start_idx].open:.6g}",
        f"Simulated: {start_ts} → {end_ts} · {res.bars_total} bars "
        f"({m['pct_in_range']:.1f}% fully in range)", "",
        f"Grid: {cfg.lower:.6g} – {cfg.upper:.6g}, {cfg.num_grids} {cfg.grid_type} grids, "
        f"{cfg.direction}, {cfg.leverage:g}x, investment {cfg.investment_usd:,.0f} USDT, "
        f"maker {cfg.maker_fee_pct:g}% / taker {cfg.taker_fee_pct:g}%",
        f"Stops: {stop_bottom if stop_bottom else 'none'} / {stop_top if stop_top else 'none'} "
        f"({a.stop_mode} mode) · {funding_note}",
        f"Inventory caps: long={a.max_long_cells or 'unlimited'} short={a.max_short_cells or 'unlimited'} · "
        f"ADX gate: {(f'>= {a.adx_gate:g} pauses new opens' if a.adx_gate > 0 else 'off')} · "
        f"ER gate: {(f'>= {a.er_gate:g} pauses new longs' if a.er_gate > 0 else 'off')} · "
        f"Re-center: {(f'after {a.recenter_after_bars} closes outside (center={'EMA%d' % a.midline_span if a.midline_span else 'close'})' if a.recenter_after_bars > 0 else 'off')} · "
        f"Stop-resume cooldown: {a.stop_resume_cooldown_bars} bars · "
        f"Same-bar roundtrips: {'blocked' if a.no_same_bar_roundtrip else 'allowed'} · "
        f"Forced-exit slip: {a.forced_slip_pct:g}%",
        f"Spacing check: min spacing {spacing['min_spacing_pct']:.3f}% vs round-trip cost "
        f"{spacing['roundtrip_cost_pct']:.3f}% = {spacing['spacing_cost_multiple']:.1f}x "
        f"({'OK' if spacing['spacing_ok'] else 'WARNING: spacing too tight for fees'})",
        f"Worst case at bounds (full inventory): long@lower {worst['worst_long_at_lower']:+,.0f} USDT, "
        f"short@upper {worst['worst_short_at_upper']:+,.0f} USDT "
        f"({100*worst['worst_long_at_lower']/a.investment:+.1f}% / "
        f"{100*worst['worst_short_at_upper']/a.investment:+.1f}% of margin)",
        (f"Trailing stop (per cell): {a.trail_mode} "
         f"({a.trail_pct:g}% of price)" if a.trail_mode == "pct" else
         f"Trailing stop (per cell): atr ({a.trail_atr_mult:g} x ATR14)"
         if a.trail_mode == "atr" else "Trailing stop: OFF"), "",
        "## Result", "",
        f"- Net PnL: **{m['net_pnl']:+,.2f} USDT ({m['net_ret_pct']:+.2f}% of margin)**",
        f"- Realized (closed cells): {m['realized_pnl']:+,.2f} · Funding: {m['funding_pnl']:+,.2f} "
        f"· Unrealized: {m['unrealized']:+,.2f}",
        f"- Fees paid: {m['fees_paid']:,.2f} USDT · Fills: {m['fills']} · Round trips: {m['round_trips']} "
        f"· Trailing-stop exits: {m['trail_closes']}",
        f"- Max drawdown (net equity): {m['max_dd_usd']:,.2f} USDT ({m['max_dd_pct_of_margin']:.2f}% of margin) · "
        f"Worst net point: {m['min_net_equity']:+,.2f} · Max gross inventory: "
        f"{m['max_gross_inventory_usd']:,.0f} USDT · Re-centers: {m['recenters']}",
        f"- Open inventory at end: {m['final_net_qty']:+.6f} {a.symbol[:-4] if a.symbol.endswith('USDT') else ''}",
        f"- Buy & hold over same window: {bench:+.2f}% · Excess: {m['net_ret_pct'] - bench:+.2f} pp",
        (f"- **STOP HIT:** {res.stop_hit[2]} bound @ {res.stop_hit[1]:.6g} — inventory "
         f"force-closed at taker ({res.forced_cells} cells on last stop, {m['stops_count']} stops total)"
         + (f", resumed after {a.stop_resume_cooldown_bars}-bar cooldown." if a.stop_resume_cooldown_bars > 0
            else ", bot halted.")
         if res.stop_hit else "- Stop bounds never breached."),
        "", "## Caveats",
        "- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). "
        "Use for config comparison, not capital sizing; fill counts are a lower-bound-style "
        "approximation and queue position is ignored.",
        "- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.",
        "- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.",
        "",
    ]
    (out / "report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"Wrote {out/'report.md'}, results.csv{', trades.csv' if res.fills else ''}")


if __name__ == "__main__":
    main()
