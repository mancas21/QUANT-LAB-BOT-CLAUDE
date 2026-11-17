"""
fetch_binance.py - download real klines + funding rates from the Binance public data
vault (data.binance.vision, no API key) and write quant_lab-ready CSVs into data/.

Output files: <SYMBOL>_<TF>.csv with columns time(ms), open, high, low, close, volume
[, funding_rate]. funding_rate is non-zero only on the bar that CONTAINS the funding
instant (bar open == funding time for 1h/15m bars), which is exactly how engine.py
charges it.

Usage:
    python fetch_binance.py --symbols BTCUSDT ETHUSDT SOLUSDT --timeframes 1h \
                            --start 2024-01 --end 2026-09 --out data
    # monthly zips only cover complete months; --daily-through completes the
    # month in progress with the daily vault (up to yesterday, never today's
    # unfinished bar):
    python fetch_binance.py --start 2024-01 --end 2026-10 --daily-through 2026-11-16
Notes:
  - USDT-M perpetual futures data (funding applies there).
  - Binance switched kline timestamps to microseconds for 2025+ files; everything is
    normalised to milliseconds here.
  - Monthly zips are used, so the last complete month is the newest available;
    the partial current month comes from daily zips.
  - Funding for the partial month comes from the public REST endpoint
    (fapi/v1/fundingRate): the vault has no daily funding prefix and no
    monthly file until the month closes.
"""
import argparse
import io
import json
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd

KLINE_COLS = ["open_time", "open", "high", "low", "close", "volume", "close_time",
              "quote_volume", "trades", "taker_buy_volume", "taker_buy_quote_volume", "ignore"]
BASE = "https://data.binance.vision/data/futures/um/monthly"
DAILY = "https://data.binance.vision/data/futures/um/daily"
FUNDING_REST = "https://fapi.binance.com/fapi/v1/fundingRate"


def _get(url, tries=3):
    last = None
    for i in range(tries):
        try:
            req = Request(url, headers={"User-Agent": "quant-lab-research/1.0"})
            with urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
    raise RuntimeError(f"{url}: {last}")


def _zip_csv(url) -> pd.DataFrame:
    raw = _get(url)
    zf = zipfile.ZipFile(io.BytesIO(raw))
    name = zf.namelist()[0]
    text = zf.read(name).decode("utf-8")
    head = text.split("\n", 1)[0]
    skip = 0 if head.split(",")[0].strip().strip('"').isdigit() else 1  # rare header row
    return pd.read_csv(io.StringIO(text), header=None, skiprows=skip)


def _to_ms(s: pd.Series) -> pd.Series:
    s = pd.to_numeric(s, errors="coerce")
    return (s // 1000).astype("int64") if (s.dropna() > 1e14).any() else s.astype("int64")


def fetch_klines(sym, tf, month, base=BASE) -> pd.DataFrame | None:
    url = f"{base}/klines/{sym}/{tf}/{sym}-{tf}-{month}.zip"
    try:
        df = _zip_csv(url)
    except RuntimeError as e:
        print(f"  missing klines {sym} {tf} {month}: {e.__cause__ or e}")
        return None
    df = df.iloc[:, :12]
    df.columns = KLINE_COLS
    df["open_time"] = _to_ms(df["open_time"])
    for c in ("open", "high", "low", "close", "volume"):
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df[["open_time", "open", "high", "low", "close", "volume"]]


def fetch_funding(sym, month, base=BASE) -> pd.DataFrame | None:
    url = f"{base}/fundingRate/{sym}/{sym}-fundingRate-{month}.zip"
    try:
        df = _zip_csv(url)
    except RuntimeError as e:
        print(f"  missing funding {sym} {month}: {e.__cause__ or e}")
        return None
    rate = pd.to_numeric(df.iloc[:, -1], errors="coerce")          # last col = last_funding_rate
    out = pd.DataFrame({"open_time": _to_ms(df.iloc[:, 0]), "funding_rate": rate})
    return out.dropna()


def _daily_tail(last_ms: int, through: str) -> list[str]:
    """Days after the last monthly bar up to `through` (inclusive), YYYY-MM-DD."""
    last_day = pd.to_datetime(last_ms, unit="ms").date()
    end = pd.Timestamp(through).date()
    if end <= last_day:
        return []
    return [d.strftime("%Y-%m-%d") for d in pd.date_range(last_day + pd.Timedelta(days=1), end)]


def fetch_funding_rest(sym, start_ms, end_ms) -> pd.DataFrame | None:
    """Funding events from the public REST endpoint, paginated by fundingTime.

    The vault publishes funding only in monthly zips and lags the current month;
    this fills the tail with the same numbers the exchange actually charged.
    """
    rows, cursor = [], int(start_ms)
    while cursor <= end_ms:
        url = f"{FUNDING_REST}?symbol={sym}&startTime={cursor}&endTime={int(end_ms)}&limit=1000"
        try:
            batch = json.loads(_get(url))
        except Exception as e:  # noqa: BLE001
            print(f"  funding REST failed {sym} from {cursor}: {e}")
            break
        if not batch:
            break
        rows += [(int(r["fundingTime"]), float(r["fundingRate"])) for r in batch]
        last = int(batch[-1]["fundingTime"])
        if last <= cursor:
            break
        cursor = last + 1
    if not rows:
        return None
    return pd.DataFrame(rows, columns=["open_time", "funding_rate"]).drop_duplicates("open_time")


def fetch_symbol(sym, tf, months, out: Path, daily_through: str | None = None) -> None:
    print(f"{sym} {tf}: downloading {len(months)} months...")
    with ThreadPoolExecutor(max_workers=8) as ex:
        ks = list(ex.map(lambda m: fetch_klines(sym, tf, m), months))
        fs = list(ex.map(lambda m: fetch_funding(sym, m), months))
    monthly = pd.concat([x for x in ks if x is not None]).drop_duplicates("open_time").sort_values("open_time")
    if daily_through:
        days = _daily_tail(int(monthly["open_time"].max()), daily_through)
        if days:
            print(f"  + {len(days)} daily files ({days[0]} -> {days[-1]})")
            with ThreadPoolExecutor(max_workers=8) as ex:
                ks += list(ex.map(lambda d: fetch_klines(sym, tf, d, DAILY), days))
    k = pd.concat([x for x in ks if x is not None]).drop_duplicates("open_time").sort_values("open_time")
    f = pd.concat([x for x in fs if x is not None]).drop_duplicates("open_time").sort_values("open_time")
    if len(f):
        last_f, last_k = int(f["open_time"].max()), int(k["open_time"].max())
        if last_f < last_k:
            print(f"  + funding REST {pd.to_datetime(last_f + 1, unit='ms'):%Y-%m-%d} -> "
                  f"{pd.to_datetime(last_k, unit='ms'):%Y-%m-%d}")
            fr = fetch_funding_rest(sym, last_f + 1, last_k)
            if fr is not None:
                f = pd.concat([f, fr]).drop_duplicates("open_time").sort_values("open_time")

    step_ms = int(k["open_time"].diff().median())
    f["open_time"] = (f["open_time"] // step_ms) * step_ms   # instant -> containing bar
    k = k.merge(f, on="open_time", how="left")
    k["funding_rate"] = k["funding_rate"].fillna(0.0)
    k = k.dropna(subset=["open", "high", "low", "close"]).reset_index(drop=True)

    dest = out / f"{sym}_{tf}.csv"
    k.to_csv(dest, index=False)
    span = (pd.to_datetime(k.open_time.iloc[0], unit="ms"), pd.to_datetime(k.open_time.iloc[-1], unit="ms"))
    print(f"  wrote {dest.name}: {len(k)} bars, {span[0].date()} -> {span[1].date()}, "
          f"funding events {int((k.funding_rate != 0).sum())}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", nargs="+", default=["BTCUSDT", "ETHUSDT", "SOLUSDT"])
    ap.add_argument("--timeframes", nargs="+", default=["1h"], help="applied to every symbol")
    ap.add_argument("--start", default="2024-01", help="YYYY-MM inclusive")
    ap.add_argument("--end", default="2026-09", help="YYYY-MM inclusive")
    ap.add_argument("--out", default="data")
    ap.add_argument("--daily-through", default=None,
                    help="YYYY-MM-DD: complete the current month with daily vault files up to this date (inclusive)")
    a = ap.parse_args()

    months = pd.period_range(a.start, a.end, freq="M").astype(str).tolist()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for sym in a.symbols:
        for tf in a.timeframes:
            fetch_symbol(sym, tf, months, out, a.daily_through)


if __name__ == "__main__":
    main()
