"""
Breakout strategy with an ATR volatility filter, crypto perps adapted.

Entry: close breaks the PRIOR entry_len-bar channel high/low (channel shifted 1 bar so the
current bar never tests itself), gated by a volatility-expansion filter.
Exit:  close breaks back through the prior exit_len-bar channel on the opposite side.
Stop:  atr_mult x ATR, set by the engine from stop_distance().

Fixes vs v1:
  * channels are .shift(1) -- without it `close > rolling(N).max(high)` is never true
    (a close cannot exceed a high that contains it), so v1 could never open a trade.
  * volatility filter compares ATR to ATR's OWN moving average, not to the rolling std of
    the price LEVEL (different quantity; v1's filter passed only 1.7% of bars).
  * exit_len is actually used for the exit channel; v1 had no exit logic at all.
See specs/breakout_atr.md.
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


class BreakoutATR(Strategy):
    source = "breakout + ATR volatility expansion filter (crypto perps adaptation)"

    def __init__(self, entry_len=55, exit_len=20, atr_len=14, atr_mult=2.0, vol_ratio=1.5):
        self.entry_len, self.exit_len, self.atr_len = entry_len, exit_len, atr_len
        self.atr_mult, self.vol_ratio = atr_mult, vol_ratio
        self.name = f"Breakout_ATR_{entry_len}_{exit_len}_{atr_len}x{atr_mult}_vol{vol_ratio}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        # prior-bar channels: shift(1) so bar t never contributes to the level it tests
        hi = df["high"].rolling(self.entry_len).max().shift(1).to_numpy(float)
        lo = df["low"].rolling(self.entry_len).min().shift(1).to_numpy(float)
        xhi = df["high"].rolling(self.exit_len).max().shift(1).to_numpy(float)
        xlo = df["low"].rolling(self.exit_len).min().shift(1).to_numpy(float)

        # volatility expansion: ATR above its own trailing mean (both known at bar close)
        atr = _atr(df, self.atr_len)
        atr_base = atr.rolling(self.entry_len).mean()
        vol_ok = (atr > atr_base * self.vol_ratio).fillna(False).to_numpy()

        pos, out = 0.0, np.zeros(len(df))
        for i in range(len(df)):
            if pos == 0 and vol_ok[i] and not np.isnan(hi[i]) and not np.isnan(lo[i]):
                if c[i] > hi[i]:
                    pos = 1.0
                elif c[i] < lo[i]:
                    pos = -1.0
            elif pos == 1 and not np.isnan(xlo[i]) and c[i] < xlo[i]:
                pos = 0.0
            elif pos == -1 and not np.isnan(xhi[i]) and c[i] > xhi[i]:
                pos = 0.0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        """Price-unit stop distance known at each bar close (engine reads it unshifted)."""
        return self.atr_mult * _atr(df, self.atr_len)


STRATEGY = BreakoutATR()