"""
fetch_venues.py — one-shot multi-venue snapshot (Binance/OKX/Bybit/Kraken).

Polls every venue that lists a pair, normalizes quotes onto the pair's
reference scale (registry price/size multipliers), and reports per-venue
mid, spread, normalized basis vs the cross-venue median, 60s tape delta and
open interest where the venue publishes it. Measurement rules inherited
from trading-engines scanner-engine:

  * LIVE-ONLY: a venue that fails is named with its exact error and excluded
    from consensus — never silently dropped, never treated as zero.
  * ABSENT != ZERO: missing tape/OI renders as None, excluded from any median.
  * Basis is normalized by each venue's OWN spread (tick sizes differ 100x).

  python fetch_venues.py                  # all 12 registry pairs
  python fetch_venues.py --pairs BTC/USD,ETH/USD --window-s 60

Public endpoints only, no keys. Read-only; prints, records nothing.
"""
from __future__ import annotations

import argparse
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pairs as P  # noqa: E402
from venues import binance as V_BINANCE  # noqa: E402
from venues import bybit as V_BYBIT  # noqa: E402
from venues import kraken as V_KRAKEN  # noqa: E402
from venues import okx as V_OKX  # noqa: E402

VENUES = {"binance": V_BINANCE, "okx": V_OKX, "bybit": V_BYBIT, "kraken": V_KRAKEN}
# Default universe = the full scanner registry (12 pairs), mirroring the source engine.
DEFAULT_PAIRS = P.all_pairs()


def window_delta(trades: list[dict], window_s: float, size_mult: float):
    """Buy/sell/delta over the last `window_s` ending at the newest trade.

    Returns (buy, sell, delta, n) in reference-scale size, or all-None when
    there are no trades — absent flow is not zero flow.
    """
    if not trades:
        return None, None, None, 0
    tmax = max(float(t["ts"]) for t in trades)
    buy = sell = 0.0
    n = 0
    for t in trades:
        if float(t["ts"]) < tmax - window_s:
            continue
        q = float(t["size"]) * size_mult
        if t["taker_side"] == "buy":
            buy += q
        elif t["taker_side"] == "sell":
            sell += q
        n += 1
    if n == 0:
        return None, None, None, 0
    return buy, sell, buy - sell, n


def snapshot_pair(pair: str, window_s: float) -> dict:
    rows = []
    for venue in P.venues_for(pair):
        mod = VENUES[venue]
        pm = P.venue_price_mult(pair, venue)
        sm = P.venue_size_mult(pair, venue)
        row = dict(pair=pair, venue=venue, ok=False, error=None, mid_ref=None,
                   spread_bps=None, basis_bps=None, basis_norm=None,
                   buy=None, sell=None, delta=None, n_trades=0, oi=None, oi_ref=None)
        try:
            book = mod.fetch_depth(pair)
            row["mid_ref"] = book.mid * pm
            row["spread_bps"] = book.spread_bps
            try:
                trades = mod.fetch_trades(pair)
                b, s, d, n = window_delta(trades, window_s, sm)
                row["buy"], row["sell"], row["delta"], row["n_trades"] = b, s, d, n
            except Exception as e:  # noqa: BLE001 - tape failure != book failure
                row["error"] = f"trades: {type(e).__name__}: {str(e)[:80]}"
            oi_fn = getattr(mod, "fetch_open_interest", None)
            if oi_fn is not None:
                try:
                    row["oi"] = float(oi_fn(pair))
                except Exception:  # noqa: BLE001 - OI is optional evidence
                    row["oi"] = None
            row["ok"] = True
        except Exception as e:  # noqa: BLE001 - named failure, venue excluded
            row["error"] = f"{type(e).__name__}: {str(e)[:120]}"
        rows.append(row)

    mids = [r["mid_ref"] for r in rows if r["ok"] and r["mid_ref"] is not None]
    med = statistics.median(mids) if mids else None
    for r in rows:
        if r["ok"] and med and r["mid_ref"] is not None:
            r["basis_bps"] = (r["mid_ref"] / med - 1.0) * 10_000.0
            if r["spread_bps"]:
                r["basis_norm"] = r["basis_bps"] / r["spread_bps"]
        # OKX publishes OI in USD; convert to reference units via its own mid.
        # Binance/Bybit OI is already in reference units. Kraken spot: absent.
        if r["venue"] == "okx" and r["oi"] is not None and r["mid_ref"]:
            r["oi_ref"] = r["oi"] / r["mid_ref"]
        else:
            r["oi_ref"] = r["oi"]
    return dict(pair=pair, median_mid_ref=med, rows=rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pairs", default=",".join(DEFAULT_PAIRS),
                    help="comma list of canonical pairs, e.g. BTC/USD,ETH/USD")
    ap.add_argument("--window-s", type=float, default=60.0, help="tape delta window seconds")
    a = ap.parse_args()

    any_ok = False
    for pair in [p.strip() for p in a.pairs.split(",") if p.strip()]:
        snap = snapshot_pair(pair, a.window_s)
        print(f"\n{pair}  median_mid(ref scale)={snap['median_mid_ref']}")
        print(f"{'venue':9} {'status':28} {'mid_ref':>14} {'spread_bps':>10} "
              f"{'basis_bps':>10} {'norm':>7} {'n_tr':>5} {'delta(ref)':>16} {'OI(ref)':>16}")
        for r in snap["rows"]:
            if not r["ok"]:
                print(f"{r['venue']:9} FAILED: {r['error']}")
                continue
            any_ok = True
            f = lambda v, spec="{:,.4f}": (spec.format(v) if v is not None else "-")  # noqa: E731
            print(f"{r['venue']:9} {'ok':28} {f(r['mid_ref']):>14} {f(r['spread_bps'], '{:,.2f}'):>10} "
                  f"{f(r['basis_bps'], '{:+,.2f}'):>10} {f(r['basis_norm'], '{:+,.2f}'):>7} "
                  f"{r['n_trades']:>5} {f(r['delta'], '{:+,.2f}'):>16} {f(r['oi_ref'], '{:,.0f}'):>16}")
    print("\nAbsent tape/OI shows as '-' (excluded, never zero). Failed venues are named above.")
    print("Sizes/OI in reference units: registry multipliers incl. OKX ctVal")
    print("(measured live 2026-12-10, see pairs.py); OKX OI converted USD->ref via mid.")
    sys.exit(0 if any_ok else 2)


if __name__ == "__main__":
    main()
