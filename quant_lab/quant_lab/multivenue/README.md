# multivenue/ — multi-venue data + measurement integrity + order-flow tape

Vendored (2026-12-10) from the sibling repo **`mancas21/trading-engines`**
(`scanner-engine/` + `market-data-bridge/core.py`), same owner. That repo's doctrine is
**read-only data/analysis — no strategies, no backtests, no orders**; this lab is the
validation side. Only the data/measurement layer crosses over: no signals, gates or
execution logic was imported, and nothing here places orders or needs API keys
(public endpoints only, stdlib-only transport).

## What's inside

| File | Origin | Role |
|---|---|---|
| `http_io.py` | vendored verbatim | Direct (no-local-proxy) JSON transport with certifi TLS — the local Windows proxy breaks OKX/Bybit TLS verification (measured in source). |
| `types_.py` | vendored verbatim | Normalized `Book`/`Tape`/`Derivative`/`Snapshot`; two-sided-book invariant, `touch_imbalance=None` when empty. |
| `pairs.py` | vendored verbatim | Canonical pair registry: per-venue symbols, per-pair `min_venues` floor, reference venue, and `price_mult`/`size_mult` (the 1000PEPE case: OKX 1× price / contract sizes brought onto the 1000× reference scale, notional preserved). Covers all 12 source pairs: BTC/USD, ETH/USD, SOL/USD, XRP/USD, HYPE/USD, SUI/USD, XAU/USD, SPCX/USD, NVDA/USD, ARB/USD, JUP/USD, 1000PEPE/USD. Live-verified 2026-12-10: every pair answered on every venue that lists it (SPCX/NVDA correctly 3 venues — Kraken doesn't list them); XAU shows the documented ±22–25 bps two-contract basis (XAUT vs XAU instruments — noise by construction in the source registry, not a dislocation signal). |
| `venues/{binance,okx,bybit,kraken}.py` | vendored verbatim | Public REST adapters: depth, trades, klines/CVD, closed-bar selection (ceil semantics), open interest where published. Includes the measured gotchas (Binance aggTrades `m` inversion → taker side; OKX singular `/ticker`, no taker-buy in candles). |
| `flow.py` | vendored verbatim | Fixed-time-window CVD (`window_cvd`, `BarCVD`): absent flow → `None`, never 0; coverage reported. |
| `outcomes.py` | vendored verbatim | Exit-bar selection (first **closed** bar at/after horizon, ceil) shared by venues. |
| `recorder.py` | vendored verbatim | SQLite verdicts ledger with the measurement-integrity guards: raw `forward_return` storage, `direction=0` exclusion, unclosed-bar refusal, fill-venue = exit-venue (`price_basis_ok` + known `ref_venue`), per-row `horizon_bars`. |
| `market_state.py` | vendored verbatim (`market-data-bridge/core.py`) | In-memory Binance Futures state: trade tape delta/CVD, top-20 depth imbalance EMA, liquidations, derivatives — explicit provenance, live-only. |
| `ledger.py` | **new** (this lab) | Audit layer over the recorder DB: directed returns derived at audit time, per-pair expectancy with the significance gate (**suppress** iff mean<0 ∧ n≥50 ∧ t≤−1.65; **edge_candidate** iff mean>0 ∧ n≥50 ∧ t≥+1.65; else inconclusive), excluded-row accounting. |
| `tape.py` | **new** (this lab) | Persistence for flow: append-only JSONL tape/depth recorder, load-back, fixed-interval bar aggregation with cumulative CVD, and a feeder into `MarketState`. (The bridge alone keeps tape only in memory.) |
| `fetch_venues.py` | **new** (this lab) | One-shot CLI poll of all venues per pair: reference-scale mids, per-venue spread, basis normalized by own spread, 60 s tape delta, OI. Failed venues are **named** and excluded; absent tape/OI is `-`, never zero. |
| `selftest_multivenue.py` | **new** (this lab) | 22 offline checks — **22/22 PASS** (registry/multipliers incl. OKX ctVal, venue parsers, ledger exclusions + significance gate, tape round-trip/aggregation, bridge state). No network. |

## Usage

```powershell
cd quant_lab\quant_lab\multivenue
python selftest_multivenue.py                                   # offline, must pass 20/20
python fetch_venues.py --pairs BTC/USD,ETH/USD,SOL/USD          # live public snapshot
```

```python
import recorder as RC, ledger as L
db = RC.open_db("outcomes.db")
rid = L.record_observation(db, "BTC/USD", ts, direction=+1, horizon_bars=5,
                           fill_price=px, venues_live=4, ref_venue="binance")
L.resolve_observation(db, rid, forward_return_raw, exit_close_ms)  # raw, never adjusted
print(L.audit(db))   # per-pair expectancy + significance verdict
```

## Known limitations (honest)

- **OKX contract sizes ARE normalized (measured live 2026-12-10):** `ctVal` per instrument
  (BTC 0.01, ETH 0.1, XRP 100, HYPE 0.1, XAU 0.001, ARB/JUP 10, SOL/SUI/SPCX/NVDA 1,
  PEPE 10,000,000) is recorded in `pairs.py` as OKX `size_mult` (contracts → reference
  units; PEPE's pre-existing 10,000 = ctVal/1000 confirmed by the same measurement).
  OKX OI is USD-denominated in the adapter; `fetch_venues` converts it to reference
  units via the venue mid. Live check after the fix: OKX BTC 60 s delta −1.55 BTC vs
  Binance −17.39 BTC — same scale, comparable. Re-measure if OKX ever changes ctVal.
- `market_state.py` is **live-only in-memory state**; persistence comes from `tape.py`
  recorders fed by whoever polls the venues — there is no historical L2/tape archive yet,
  so tick-fidelity grid backtests still need a recording run first.
- The poller/server layer of the source repo (`:8090` service, rules/verdicts) was
  deliberately **not** vendored: quant-lab consumes data + measurement, per both repos'
  doctrines. Kraken spot has no OI (shown as absent, correctly).
- Venue symbols/facts in `pairs.py` were measured 2026-10/11 in the source repo; re-verify
  against live APIs before trusting a new pair (their `tests/live_*.py` probes are the
  template).
