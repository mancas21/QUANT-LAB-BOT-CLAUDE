"""
selftest.py - proves the ENGINE is honest before any strategy is trusted.
Uses synthetic random-walk data only. Nothing here says anything about real markets.
Also writes demo_data/SYNTH_1h.csv so run.py can be exercised end to end.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from engine import Strategy, backtest, buy_and_hold, check_lookahead  # noqa: E402

sys.path.insert(0, str(Path(__file__).parent / "strategies" / "archive"))
from example_strategies import DonchianBreakout, SmaCross  # noqa: E402


def synth(seed=1, n=8000, vol=0.006):
    rng = np.random.default_rng(seed)
    close = 100 * np.exp(np.cumsum(rng.normal(0, vol, n)))
    open_ = np.r_[100.0, close[:-1]]
    hi = np.maximum(open_, close) * (1 + np.abs(rng.normal(0, vol / 3, n)))
    lo = np.minimum(open_, close) * (1 - np.abs(rng.normal(0, vol / 3, n)))
    idx = pd.date_range("2025-01-01", periods=n, freq="1h", tz="UTC")
    return pd.DataFrame(dict(open=open_, high=hi, low=lo, close=close, volume=1.0), index=idx)


class Fixed(Strategy):
    def __init__(self, s, stop_pct=None):
        self.s, self.name, self.stop_pct = np.asarray(s, float), "fixed", stop_pct

    def signals(self, df):
        return pd.Series(self.s[: len(df)], index=df.index)


class Cheater(Strategy):
    name = "cheater_uses_next_bar"

    def signals(self, df):
        return np.sign(df["close"].shift(-1) - df["close"]).fillna(0)


class RandomPos(Strategy):
    def __init__(self, seed):
        self.seed, self.name = seed, f"rand{seed}"

    def signals(self, df):
        rng = np.random.default_rng(self.seed)
        pos, out = 0, np.zeros(len(df))
        for i in range(len(df)):
            if rng.random() < 0.03:
                pos = rng.choice([-1, 0, 1])
            out[i] = pos
        return pd.Series(out, index=df.index)


results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def tiny(opens, highs, lows, closes):
    idx = pd.date_range("2025-01-01", periods=len(opens), freq="1h", tz="UTC")
    return pd.DataFrame(dict(open=opens, high=highs, low=lows, close=closes), index=idx)


def main():
    df = synth()
    Path("demo_data").mkdir(exist_ok=True)
    out = df.copy(); out.insert(0, "time", (df.index.astype("int64") // 10**6)); out.to_csv("demo_data/SYNTH_1h.csv", index=False)

    # 1. flat strategy never changes equity
    r = backtest(df, Fixed(np.zeros(len(df))), 4, 2)
    check("flat strategy leaves equity untouched", r["equity"].iloc[-1] == 10_000 and len(r["trades"]) == 0)

    # 2. signal at close of bar k fills at OPEN of bar k+1, exit at open of k+2 (zero costs)
    k = 100
    s = np.zeros(len(df)); s[k] = 1
    r = backtest(df, Fixed(s), 0, 0)
    t = r["trades"].iloc[0]
    exact = (t.entry_time == df.index[k + 1] and t.entry_px == df.open.iloc[k + 1] and
             t.exit_time == df.index[k + 2] and t.exit_px == df.open.iloc[k + 2])
    check("signal on bar k fills at open of bar k+1 (no look-ahead)", exact)

    # 3. cost accounting matches closed-form for one round trip
    r = backtest(df, Fixed(s), 10, 5)
    fee, sl = 10 / 1e4, 5 / 1e4
    f1, f2 = df.open.iloc[k + 1] * (1 + sl), df.open.iloc[k + 2] * (1 - sl)
    expected = f2 / f1 * (1 - fee) - fee - 1
    check("fee+slippage match closed-form round trip", abs(r["trades"].iloc[0].ret - expected) < 1e-9,
          f"(got {r['trades'].iloc[0].ret:.8f}, expected {expected:.8f})")

    # 4. stop fills at stop price; no instant re-entry while signal stays long
    d = tiny([100] * 8, [100.5] * 8, [99.5, 99.5, 99.5, 90, 99.5, 99.5, 99.5, 99.5], [100, 100, 100, 95, 100, 100, 100, 100])
    r = backtest(d, Fixed(np.ones(8), stop_pct=0.05), 0, 0)
    check("intrabar stop exits at stop price", len(r["trades"]) == 1 and abs(r["trades"].iloc[0].ret + 0.05) < 1e-9,
          f"(trades={len(r['trades'])})")

    # 5. gap through the stop fills at the open, not the stop
    d = tiny([100, 100, 100, 90, 90, 90], [100.5, 100.5, 100.5, 90.5, 90.5, 90.5],
             [99.5, 99.5, 99.5, 89.5, 89.5, 89.5], [100, 100, 100, 90, 90, 90])
    r = backtest(d, Fixed(np.ones(6), stop_pct=0.05), 0, 0)
    check("gap through stop fills at the gap open", abs(r["trades"].iloc[0].ret + 0.10) < 1e-9)

    # 6. more cost = less return, monotonically
    rets = [backtest(df, SmaCross(), f, f / 2)["equity"].iloc[-1] for f in (0, 4, 10, 25)]
    check("higher costs always lower final equity", all(a > b for a, b in zip(rets, rets[1:])),
          f"({[round(x) for x in rets]})")

    # 7. look-ahead detector
    check("look-ahead detector flags a cheating strategy", len(check_lookahead(Cheater(), df)) > 0)
    check("look-ahead detector passes SMA cross", check_lookahead(SmaCross(), df) == [])
    check("look-ahead detector passes Donchian", check_lookahead(DonchianBreakout(), df) == [])

    # 8. null test: random strategies on a driftless random walk must not show an edge after costs
    gross, net, beat = [], [], 0
    for sd in range(40):
        g = backtest(df, RandomPos(sd), 0, 0)["equity"].iloc[-1] / 1e4 - 1
        nres = backtest(df, RandomPos(sd), 4, 2)["equity"].iloc[-1] / 1e4 - 1
        gross.append(g); net.append(nres)
        beat += nres > (buy_and_hold(df, 4, 2).iloc[-1] / 1e4 - 1)
    check("null test: costs make random strategies worse on average", np.mean(net) < np.mean(gross),
          f"(mean gross {np.mean(gross)*100:.1f}%, mean net {np.mean(net)*100:.1f}%, "
          f"{beat}/40 beat B&H by luck)")

    # 9. funding: a long pays rate*notional on each carried funded bar, a short receives it
    base = df.iloc[:300].copy()
    sig = np.zeros(300)
    sig[10] = 1
    fnd = pd.Series(0.0, index=base.index)
    fnd.iloc[12] = 0.0005          # charged on bar 12, the bar the position is carried into
    d_on, d_off = base.assign(funding_rate=fnd), base.assign(funding_rate=0.0)
    qty = 1e4 / df.open.iloc[11]   # zero-fee entry: all cash converted at bar-11 open
    r_on, r_off = backtest(d_on, Fixed(sig), 0, 0), backtest(d_off, Fixed(sig), 0, 0)
    diff = r_on["equity"].iloc[-1] - r_off["equity"].iloc[-1]
    check("funding charged to long = qty*close*rate", abs(diff - (-qty * df.close.iloc[12] * 0.0005)) < 1e-9,
          f"(got {diff:.6f})")
    sig[10] = -1
    r_on, r_off = backtest(d_on, Fixed(sig), 0, 0), backtest(d_off, Fixed(sig), 0, 0)
    diff = r_on["equity"].iloc[-1] - r_off["equity"].iloc[-1]
    check("funding paid to short = |qty|*close*rate", abs(diff - (qty * df.close.iloc[12] * 0.0005)) < 1e-9,
          f"(got {diff:.6f})")

    print(f"\n{sum(results)}/{len(results)} checks passed")
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
