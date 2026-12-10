"""
Donchian channel breakout with an ATR-based stop - a real causal trend strategy that
exercises the engine's stop_distance() API. Long + short. See specs/atr_donchian.md.
Entry: close crosses beyond the prior N-bar high/low. Exit: close crosses the prior
M-bar channel on the other side, or the ATR stop (engine-managed) is hit.
"""
import numpy as np
import pandas as pd

from engine import Strategy


class AtrDonchian(Strategy):
    source = "textbook (Donchian breakout + ATR stop)"

    def __init__(self, entry=55, exit_=20, atr=14, stop_mult=3.0):
        self.entry, self.exit_, self.atr, self.stop_mult = entry, exit_, atr, stop_mult
        self.name = f"DonchianATR_{entry}_{exit_}_{atr}x{stop_mult}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        hi = df["high"].rolling(self.entry).max().shift(1).to_numpy(float)   # prior bars only
        lo = df["low"].rolling(self.entry).min().shift(1).to_numpy(float)
        xhi = df["high"].rolling(self.exit_).max().shift(1).to_numpy(float)
        xlo = df["low"].rolling(self.exit_).min().shift(1).to_numpy(float)
        pos, out = 0.0, np.zeros(len(df))
        for i in range(len(df)):
            if pos == 0 and not np.isnan(hi[i]) and c[i] > hi[i]:
                pos = 1.0
            elif pos == 0 and not np.isnan(lo[i]) and c[i] < lo[i]:
                pos = -1.0
            elif pos == 1 and not np.isnan(xlo[i]) and c[i] < xlo[i]:
                pos = 0.0
            elif pos == -1 and not np.isnan(xhi[i]) and c[i] > xhi[i]:
                pos = 0.0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        tr = pd.concat([df["high"] - df["low"],
                        (df["high"] - df["close"].shift()).abs(),
                        (df["low"] - df["close"].shift()).abs()], axis=1).max(axis=1)
        return self.stop_mult * tr.rolling(self.atr).mean()   # value AT bar close, unshifted


STRATEGY = AtrDonchian()
