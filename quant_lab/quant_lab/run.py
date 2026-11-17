"""
run.py - run every strategy in strategies/ over every CSV in data/ and write a ranked report.

  python run.py --data data --strategies strategies --out results \
                --fee-bps 4 --slip-bps 2 --rank-by calmar

Data files: <SYMBOL>_<TF>.csv, e.g. SOLUSDT_15m.csv (columns: time, open, high, low, close
[, volume, funding_rate]). Research only: this script never places orders.
"""
import argparse
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from engine import (backtest, buy_and_hold, check_lookahead, data_report,  # noqa: E402
                    load_ohlcv, metrics)

RANKS = {  # metric -> (column, higher_is_better)
    "calmar": ("calmar", True), "return": ("total_return", True),
    "excess": ("excess_vs_bh", True), "sharpe": ("sharpe", True),
    "drawdown": ("max_dd", True),  # max_dd is negative, so higher = shallower
}


def discover(d):
    out = []
    for p in sorted(Path(d).glob("*.py")):
        if p.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(p.stem, p)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        items = getattr(mod, "STRATEGIES", None) or ([mod.STRATEGY] if hasattr(mod, "STRATEGY") else [])
        for s in items:
            s.file = p.name
            out.append(s)
    return out


def pct(x):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x*100:.1f}%"


def num(x):
    if isinstance(x, float) and np.isinf(x):
        return "inf"
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.2f}"


def table(rows):
    cols = ["Strategy", "Asset", "TF", "Return", "MaxDD", "Win%", "PF", "Trades",
            "B&H Ret", "B&H DD", "vs B&H", "Flags"]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        lines.append("| " + " | ".join([
            r["strategy"], r["asset"], r["tf"], pct(r["total_return"]), pct(r["max_dd"]),
            pct(r["win_rate"]), num(r["profit_factor"]), str(r["trades"]), pct(r["bh_return"]),
            pct(r["bh_max_dd"]), pct(r["excess_vs_bh"]), ",".join(r["flags"]) or "-"]) + " |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data")
    ap.add_argument("--strategies", default="strategies")
    ap.add_argument("--out", default="results")
    ap.add_argument("--fee-bps", type=float, default=4.0, help="per side, percent of notional /100")
    ap.add_argument("--slip-bps", type=float, default=2.0, help="per fill, against you")
    ap.add_argument("--leverage", type=float, default=1.0)
    ap.add_argument("--rank-by", default="calmar", choices=RANKS)
    ap.add_argument("--min-trades", type=int, default=30)
    ap.add_argument("--banner", default="", help="text shown at the top of the report")
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    strats = discover(a.strategies)
    files = sorted(Path(a.data).glob("*.csv"))
    notes, rows, all_trades = [], [], []
    if not strats:
        notes.append(f"No strategies found in {a.strategies}/.")
    if not files:
        notes.append(f"No CSV data found in {a.data}/.")

    # strategies that peek at the future are excluded from ranking
    failed = {}
    for s in strats:
        for f in files[:1]:
            try:
                bad = check_lookahead(s, load_ohlcv(f))
            except Exception as e:  # noqa: BLE001
                failed[s.label()] = f"error: {e}"
                continue
            if bad:
                failed[s.label()] = f"look-ahead detected at bars {bad[:5]}"

    data_notes = []
    for f in files:
        sym, _, tf = f.stem.rpartition("_")
        sym = sym or f.stem
        tf = tf or "unknown"
        df = load_ohlcv(f)
        rep = data_report(df)
        data_notes.append((f.name, rep))
        if rep["nans"] or rep["bad_bars"]:
            notes.append(f"SKIPPED {f.name}: {rep['nans']} NaN values, {rep['bad_bars']} invalid bars.")
            continue
        bh = buy_and_hold(df, a.fee_bps, a.slip_bps)
        for s in strats:
            if s.label() in failed:
                continue
            try:
                res = backtest(df, s, a.fee_bps, a.slip_bps, a.leverage)
                m = metrics(df, res, bh, rep["bars_per_year"], min_trades=a.min_trades)
            except Exception as e:  # noqa: BLE001
                notes.append(f"FAILED {s.label()} on {f.name}: {e}")
                continue
            m.update(strategy=s.label(), asset=sym, tf=tf, source=getattr(s, "source", ""),
                     file=getattr(s, "file", ""))
            rows.append(m)
            if len(res["trades"]):
                t = res["trades"].copy()
                t.insert(0, "strategy", s.label()); t.insert(1, "asset", sym); t.insert(2, "tf", tf)
                all_trades.append(t)

    # ----- outputs
    res_df = pd.DataFrame(rows)
    if not res_df.empty:
        res_df.assign(flags=res_df["flags"].map(",".join),
                      period_returns=res_df["period_returns"].map(lambda p: ";".join(f"{x:.4f}" for x in p))
                      ).to_csv(out / "results.csv", index=False)
    if all_trades:
        pd.concat(all_trades).to_csv(out / "trades.csv", index=False)

    col, hib = RANKS[a.rank_by]
    ranked = sorted(rows, key=lambda r: (-1e18 if pd.isna(r[col]) else r[col]), reverse=hib)
    ok = [r for r in ranked if not r["flags"]]
    losers = [r for r in ranked if r["total_return"] <= 0]
    lost_bh = [r for r in ranked if r["total_return"] > 0 and r["excess_vs_bh"] <= 0]

    L = []
    if a.banner:
        L += [f"> **{a.banner}**", ""]
    L += ["# Strategy research report", "",
          f"Costs: {a.fee_bps} bps fee/side + {a.slip_bps} bps slippage/fill, leverage {a.leverage}x, "
          f"applied to every run including stops and the final close. Signals at bar close, fills at next open. "
          f"Ranked by `{a.rank_by}`. Research only; no orders are placed.", "", "## Data", ""]
    for name, r in data_notes:
        L.append(f"- {name}: {r['bars']} bars, {r['start'][:10]} to {r['end'][:10]}, step {r['step']}, "
                 f"gaps {r['gaps']}, bad bars {r['bad_bars']}, NaNs {r['nans']}, "
                 f"duplicate timestamps removed {r.get('dupes', 0)}, "
                 f"funding column {'yes' if r['has_funding'] else 'NO (funding costs not modelled)'}")
    if notes:
        L += ["", "## Problems", ""] + [f"- {n}" for n in notes]
    if failed:
        L += ["", "## Excluded (could not be trusted)", ""] + [f"- {k}: {v}" for k, v in failed.items()]
    L += ["", "## Top picks", "",
          "A strategy is a pick only if it made money, beat buy-and-hold, had enough trades "
          f"(>= {a.min_trades}) and was profitable in at least 2 of 3 equal time slices.", ""]
    L += [table(ok[:10]) if ok else "No strategy passed all four checks."]
    L += ["", "## Lost money", "", table(losers) if losers else "None.",
          "", "## Made money but lost to buy-and-hold", "", table(lost_bh) if lost_bh else "None.",
          "", "## Full ranking", "", table(ranked) if ranked else "No results.",
          "", "## WHY THIS COULD STOP WORKING", "",
          "Generic risks that apply to anything in this report (strategy-specific reasons are added "
          "once real strategies and data are run):", "",
          "- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.",
          "- One lucky period: check the three-slice returns and trade count before trusting a number.",
          "- Costs are modelled, not measured: real slippage in thin books and on stops is worse.",
          "- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.",
          "- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.",
          "- Selection bias: the more strategies tried, the more likely the best one is luck.",
          "- Crowding: an edge others find gets arbitraged away."]
    (out / "report.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
