"""
tape.py — persistent order-flow tape (the piece the live bridge lacks).

market_state.py (vendored from trading-engines market-data-bridge) keeps tape
in memory only (a bounded deque). Backtests need the tape ON DISK. This module
adds the persistence + replay layer:

  * TapeRecorder appends trades and depth snapshots as JSONL (one object per
    line, flush per record) — append-only, crash-safe enough for research.
  * load_trades() reads them back sorted by time.
  * aggregate_bars() buckets trades into fixed intervals with buy/sell volume,
    delta, cumulative CVD, trade count and first/last price — the flow-bar
    shape a backtester consumes. Absent flow stays absent (empty buckets are
    omitted), never imputed as zero-flow bars.
  * feed_market_state() forwards a trade dict (venue-adapter shape:
    {ts: seconds, price, size, taker_side}) into a MarketState instance.

Research only: no networking here; fetchers live in venues/ + fetch_venues.py.
"""
from __future__ import annotations

import json
from pathlib import Path


class TapeRecorder:
    def __init__(self, trades_path, depth_path=None):
        self.trades_path = Path(trades_path)
        self.depth_path = Path(depth_path) if depth_path else None
        self.trades_path.parent.mkdir(parents=True, exist_ok=True)
        if self.depth_path:
            self.depth_path.parent.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _append(path: Path, row: dict) -> None:
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(row) + "\n")

    def append_trade(self, symbol: str, ts_ms: int, price: float, size: float,
                     taker_side: str) -> None:
        self._append(self.trades_path, {
            "symbol": str(symbol).upper(), "ts_ms": int(ts_ms),
            "price": float(price), "size": float(size),
            "taker_side": str(taker_side).lower(),
        })

    def append_depth(self, symbol: str, ts_ms: int, bids, asks) -> None:
        if self.depth_path is None:
            return
        self._append(self.depth_path, {
            "symbol": str(symbol).upper(), "ts_ms": int(ts_ms),
            "bids": [[float(p), float(q)] for p, q in bids],
            "asks": [[float(p), float(q)] for p, q in asks],
        })

    def append_trade_dict(self, symbol: str, trade: dict) -> None:
        """Venue-adapter trade shape {ts(sec), price, size, taker_side}."""
        self.append_trade(symbol, int(round(float(trade["ts"]) * 1000.0)),
                          float(trade["price"]), float(trade["size"]),
                          trade["taker_side"])


def load_trades(path, symbol: str | None = None) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            r = json.loads(line)
            if symbol is None or r["symbol"].upper() == str(symbol).upper():
                rows.append(r)
    rows.sort(key=lambda r: (r["ts_ms"], r["price"]))
    return rows


def aggregate_bars(trades: list[dict], interval_ms: int = 60_000) -> list[dict]:
    """Bucket trades into fixed intervals with delta + cumulative CVD."""
    buckets: dict[int, dict] = {}
    for t in sorted(trades, key=lambda r: r["ts_ms"]):
        start = int(t["ts_ms"]) // int(interval_ms) * int(interval_ms)
        b = buckets.get(start)
        if b is None:
            b = buckets[start] = dict(bar_start_ms=start, buy=0.0, sell=0.0,
                                      n_trades=0, first_price=float(t["price"]),
                                      last_price=float(t["price"]))
        if t["taker_side"] == "buy":
            b["buy"] += float(t["size"])
        elif t["taker_side"] == "sell":
            b["sell"] += float(t["size"])
        else:
            raise ValueError(f"unknown taker_side {t['taker_side']!r}")
        b["n_trades"] += 1
        b["last_price"] = float(t["price"])
    out = []
    cvd = 0.0
    for start in sorted(buckets):
        b = buckets[start]
        b["delta"] = b["buy"] - b["sell"]
        cvd += b["delta"]
        b["cvd"] = cvd
        out.append(b)
    return out


def feed_market_state(state, symbol: str, trade: dict) -> None:
    """Forward one venue-adapter trade into a bridge MarketState.

    Adapter shape: {ts: seconds, price, size, taker_side: 'buy'|'sell'}.
    MarketState.on_trade takes buyer_is_maker instead: a taker BUY means the
    buyer was NOT the maker.
    """
    state.on_trade(
        str(symbol).upper(),
        float(trade["price"]),
        float(trade["size"]),
        trade["taker_side"] != "buy",
        int(round(float(trade["ts"]) * 1000.0)),
    )
