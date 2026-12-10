"""
Bollinger-band mean reversion with an explicit state machine.

Entry: close pierces the band (close < lower / close > upper).
Exit:  close returns through the middle band, OR the position has been held for
       `exit_bars` bars (time stop, because the premise "it reverts" is falsified if
       it has not reverted yet).

Fixes vs v1:
  * v1 returned a bare per-bar SIGN with no state, so the engine re-entered on every
    bar the condition held (16k trades on 5m). This version holds the position until an
    exit condition fires.
  * exit_bars was declared but never used; it now drives the time stop.
  * stop_distance returned band WIDTH as if it were a stop distance; it now returns an
    ATR-based distance in price units.
See specs/mean_revert.md.
"""
import numpy as np
import pandas as pd

from engine import Strategy


def _atr(df: pd.DataFrame, n: int) -> pd.Series:
    c = df["close"]
    tr = pd.concat([df["high"] - df["low"],
                    (df["high"] - c.shift()).abs(),
                    (df["low"] - c.shift()).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


class MeanRevertBB(Strategy):
    source = "Bollinger band mean reversion with mid-band and time exits (crypto perps)"

    def __init__(self, length=20, num_std=2.0, exit_bars=5, atr_len=14, stop_mult=3.0):
        self.length, self.num_std, self.exit_bars = length, num_std, exit_bars
        self.atr_len, self.stop_mult = atr_len, stop_mult
        self.name = f"MeanRevert_BB_{length}_{num_std}_{exit_bars}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        ma = df["close"].rolling(self.length).mean()
        sd = df["close"].rolling(self.length).std()
        upper = (ma + self.num_std * sd).to_numpy(float)
        lower = (ma - self.num_std * sd).to_numpy(float)
        mid = ma.to_numpy(float)

        pos, held, out = 0.0, 0, np.zeros(len(df))
        for i in range(len(df)):
            if np.isnan(lower[i]) or np.isnan(upper[i]) or np.isnan(mid[i]):
                out[i] = pos
                continue
            if pos == 0:
                if c[i] < lower[i]:
                    pos, held = 1.0, 0
                elif c[i] > upper[i]:
                    pos, held = -1.0, 0
            else:
                held += 1
                # mean-reverted to the middle band -> thesis complete, take it
                # time stop -> thesis falsified, cut it
                if (pos > 0 and c[i] >= mid[i]) or (pos < 0 and c[i] <= mid[i]) \
                        or held >= self.exit_bars:
                    pos, held = 0.0, 0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        return self.stop_mult * _atr(df, self.atr_len)


STRATEGY = MeanRevertBB()