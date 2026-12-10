"""
run_grid_all.py — run the neutral grid across ALL 12 scanner pairs.

Universe = the multivenue registry (../multivenue/pairs.py): BTC, ETH, SOL, XRP,
HYPE, SUI, XAU, SPCX, NVDA, ARB, JUP, 1000PEPE. Each pair is traded on its
BINANCE symbol (registry venue_symbol) using the lab CSVs in ../data/, with the
same creation rules as run_grid.py's AUTO mode: range = first `--lookback-days`
low/high ± `--pad-pct`, bot created at that window's close (causal), neutral
direction, preset fees, stop bounds `--stop-buffer-pct` outside the range.

    python run_grid_all.py --out results_grid/ALL12_baseline
    python run_grid_all.py --trail-mode pct --trail-pct 2 --out results_grid/ALL12_trailpct2

Writes per-pair subdirs (report.md/results.csv/trades.csv) plus a summary
report.md + summary.csv sorted by net return. Missing CSVs are named and
skipped, never faked. Research only: no orders, no keys.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent                 # grid_bot/
LAB = HERE.parent                                       # quant_lab/quant_lab
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "multivenue"))

import pairs as P  # noqa: E402
from grid_engine import GridConfig, _atr_series, load_bars_csv, run_backtest  # noqa: E402
from presets import get_preset  # noqa: E402
from run_grid import bars_per_day, buy_and_hold_ret, suggest_range, suggest_range_atr  # noqa: E402


def safe(pair: str) -> str:
    return pair.replace("/", "_").replace("+", "")


def run_pair(pair, cfg_kwargs, bars, preset, a):
    bpd = bars_per_day(bars)
    lb = max(10, int(round(a.lookback_days * bpd)))
    if len(bars) <= lb:
        raise ValueError(f"only {len(bars)} bars, need > {lb} for lookback")
    creation_atr = None
    if a.range_mode == "atr":
        lower, upper, start_idx, creation_atr = suggest_range_atr(bars, lb, a.range_k, a.midline_span)
    else:
        lower, upper, start_idx = suggest_range(bars, lb, a.pad_pct)
        creation_atr = float(_atr_series(bars, 14)[lb - 1])
        if not (creation_atr > 0):
            creation_atr = None
    if a.stop_mode == "atr":
        if creation_atr is None:
            raise ValueError("creation ATR unavailable for atr stops")
        stop_bottom = lower - a.stop_atr_mult * creation_atr
        stop_top = upper + a.stop_atr_mult * creation_atr
    else:
        stop_bottom = lower * (1 - a.stop_buffer_pct / 100.0) if a.stop_buffer_pct > 0 else None
        stop_top = upper * (1 + a.stop_buffer_pct / 100.0) if a.stop_buffer_pct > 0 else None
    cfg = GridConfig(lower=lower, upper=upper, stop_bottom=stop_bottom,
                     stop_top=stop_top, **cfg_kwargs)
    res = run_backtest(cfg, bars, start_idx=start_idx)
    bench = buy_and_hold_ret(bars, start_idx, a.investment)
    m = res.metrics(bench_ret_pct=bench)
    m.update(pair=pair, binance_symbol=P.venue_symbol(pair, "binance"),
             creation_ts=int(bars[start_idx].ts), bars_file_bars=len(bars))
    return cfg, res, m


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tf", default="1h")
    ap.add_argument("--data", default=str(LAB / "data"))
    ap.add_argument("--preset", default="binance", choices=["binance", "okx", "pionex"])
    ap.add_argument("--direction", default="neutral", choices=["neutral", "long", "short"])
    ap.add_argument("--grids", type=int, default=60)
    ap.add_argument("--type", default=None, choices=["arithmetic", "geometric"])
    ap.add_argument("--investment", type=float, default=10_000.0)
    ap.add_argument("--leverage", type=float, default=None)
    ap.add_argument("--stop-buffer-pct", type=float, default=5.0)
    ap.add_argument("--lookback-days", type=float, default=30.0)
    ap.add_argument("--pad-pct", type=float, default=1.0)
    ap.add_argument("--range-mode", default="window", choices=["window", "atr"])
    ap.add_argument("--range-k", type=float, default=20.0)
    ap.add_argument("--stop-mode", default="pct", choices=["pct", "atr"])
    ap.add_argument("--stop-atr-mult", type=float, default=5.0)
    ap.add_argument("--max-long-cells", type=int, default=0)
    ap.add_argument("--max-short-cells", type=int, default=0)
    ap.add_argument("--adx-gate", type=float, default=0.0)
    ap.add_argument("--recenter-after-bars", type=int, default=0)
    ap.add_argument("--er-gate", type=float, default=0.0)
    ap.add_argument("--midline-span", type=int, default=0)
    ap.add_argument("--no-same-bar-roundtrip", action="store_true")
    ap.add_argument("--forced-slip-pct", type=float, default=0.0)
    ap.add_argument("--stop-resume-cooldown-bars", type=int, default=0)
    ap.add_argument("--trail-mode", default="off", choices=["off", "pct", "atr"])
    ap.add_argument("--trail-pct", type=float, default=2.0)
    ap.add_argument("--trail-atr-mult", type=float, default=2.0)
    ap.add_argument("--no-funding", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    preset = get_preset(a.preset)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cfg_kwargs_base = dict(
        grid_type=a.type or preset.default_grid_type,
        investment_usd=a.investment,
        leverage=a.leverage if a.leverage is not None else preset.default_leverage,
        direction=a.direction,
        maker_fee_pct=preset.maker_fee_pct, taker_fee_pct=preset.taker_fee_pct,
        use_funding=not a.no_funding,
        trail_mode=a.trail_mode, trail_pct=a.trail_pct, trail_atr_mult=a.trail_atr_mult,
        num_grids=a.grids,
        max_long_cells=a.max_long_cells or None, max_short_cells=a.max_short_cells or None,
        adx_gate_thresh=a.adx_gate, recenter_after_bars=a.recenter_after_bars,
        er_gate_max=a.er_gate, midline_span=a.midline_span,
        no_same_bar_roundtrip=a.no_same_bar_roundtrip,
        forced_slip_pct=a.forced_slip_pct,
        stop_resume_cooldown_bars=a.stop_resume_cooldown_bars,
    )

    rows = []
    for pair in P.all_pairs():
        bsym = P.venue_symbol(pair, "binance")
        path = Path(a.data) / f"{bsym}_{a.tf}.csv"
        if not path.exists():
            print(f"{pair:14s} SKIPPED missing {path.name} (fetch it first)")
            rows.append(dict(pair=pair, binance_symbol=bsym, error=f"missing {path.name}"))
            continue
        try:
            bars = load_bars_csv(path)
            cfg, res, m = run_pair(pair, dict(cfg_kwargs_base, symbol=bsym), bars, preset, a)
        except Exception as e:  # noqa: BLE001
            print(f"{pair:14s} FAILED {type(e).__name__}: {e}")
            rows.append(dict(pair=pair, binance_symbol=bsym, error=f"{type(e).__name__}: {e}"))
            continue
        sub = out / safe(pair)
        sub.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([m]).to_csv(sub / "results.csv", index=False)
        if res.fills:
            pd.DataFrame(res.fills).to_csv(sub / "trades.csv", index=False)
        (sub / "report.md").write_text(
            f"# Neutral Grid — {pair} ({bsym}, {preset.display})\n\n"
            f"- Range: {cfg.lower:.6g} – {cfg.upper:.6g} ({cfg.num_grids} {cfg.grid_type}, {cfg.direction})\n"
            f"- Net PnL: {m['net_pnl']:+,.2f} USDT ({m['net_ret_pct']:+.2f}% of margin) · "
            f"Realized {m['realized_pnl']:+,.2f} · Funding {m['funding_pnl']:+,.2f} · "
            f"Unrealized {m['unrealized']:+,.2f}\n"
            f"- Fees {m['fees_paid']:,.2f} · Fills {m['fills']} · Round trips {m['round_trips']} · "
            f"Trailing exits {m['trail_closes']} · MaxDD {m['max_dd_pct_of_margin']:.2f}% of margin\n"
            f"- In-range bars {m['pct_in_range']:.1f}% · B&H {m['bench_ret_pct']:+.2f}% · "
            f"Excess {m['excess_vs_bh_pct']:+.2f} pp\n"
            f"- Stopped: {m['stopped']} {m['stop_info']}\n",
            encoding="utf-8")
        rows.append(m)
        print(f"{pair:14s} ({bsym:12s}) net {m['net_ret_pct']:+7.2f}% | MaxDD {m['max_dd_pct_of_margin']:5.1f}% | "
              f"RT {m['round_trips']:4d} | trail {m['trail_closes']:3d} | stopped={m['stopped']}")

    df = pd.DataFrame(rows)
    df.to_csv(out / "summary.csv", index=False)
    ok = df[df.get("net_ret_pct").notna()] if "net_ret_pct" in df else df
    ranked = ok.sort_values("net_ret_pct", ascending=False) if len(ok) else ok
    trail_desc = ("off" if a.trail_mode == "off" else
                  f"pct {a.trail_pct:g}%" if a.trail_mode == "pct" else f"atr {a.trail_atr_mult:g}x")
    L = [f"# Neutral Grid — ALL 12 scanner pairs ({a.tf}, {preset.display})", "",
         f"Config: {a.grids} {cfg_kwargs_base['grid_type']} grids, {a.direction}, "
         f"{cfg_kwargs_base['leverage']:g}x, investment {a.investment:,.0f} USDT, "
         f"auto-range {a.range_mode} ({a.lookback_days:g}d), stops {a.stop_mode}, "
         f"caps L{a.max_long_cells or '-'} S{a.max_short_cells or '-'}, "
         f"ADX gate {a.adx_gate:g}, recenter {a.recenter_after_bars}, "
         f"trailing stop: {trail_desc}, funding {'on' if not a.no_funding else 'OFF'}", "",
         "Universe = multivenue registry (trading-engines scanner pairs), Binance symbols. "
         "OHLC-bar simulation caveats apply (see grid_bot/README.md).", "",
         "| Pair | Binance | Range | Net % | MaxDD % | RT | Trail exits | Fees | B&H % | Excess pp | Stopped |",
         "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for _, r in ranked.iterrows():
        L.append(f"| {r['pair']} | {r['binance_symbol']} | {r['lower']:.4g}–{r['upper']:.4g} | "
                 f"{r['net_ret_pct']:+.2f} | {r['max_dd_pct_of_margin']:.2f} | {int(r['round_trips'])} | "
                 f"{int(r['trail_closes'])} | {r['fees_paid']:,.0f} | {r['bench_ret_pct']:+.2f} | "
                 f"{r['excess_vs_bh_pct']:+.2f} | {bool(r['stopped'])} |")
    errs = df[df.get("error").notna()] if "error" in df else []
    if len(errs):
        L += ["", "## Skipped/failed (named, never faked)"] + \
             [f"- {r['pair']} ({r['binance_symbol']}): {r['error']}" for _, r in errs.iterrows()]
    (out / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"\nWrote {out/'report.md'} and summary.csv ({len(ok)} pairs ran)")


if __name__ == "__main__":
    main()
