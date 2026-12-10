"""
Time-series momentum with a volatility filter. Sign of the trailing N-bar return,
flat when current ATR% is in the top decile of its own trailing history (crypto vol
spikes are where momentum strategies get chopped up). Long + short. Fully causal:
every window ends at the current bar. See specs/ts_momentum.md.
"""
import numpy as np
import pandas as pd

from engine import Strategy


class TsMomentum(Strategy):
    source = "quantpedia-style TS momentum, adapted for crypto perps"

    def __init__(self, lookback=168, atr=14, vol_ma=720, vol_q=0.90):
        self.lookback, self.atr, self.vol_ma, self.vol_q = lookback, atr, vol_ma, vol_q
        self.name = f"TsMom_{lookback}_vol{int(vol_q*100)}"

    def signals(self, df):
        c = df["close"]
        mom = np.sign(c - c.shift(self.lookback))
        tr = pd.concat([df["high"] - df["low"],
                        (df["high"] - c.shift()).abs(),
                        (df["low"] - c.shift()).abs()], axis=1).max(axis=1)
        atrp = tr.rolling(self.atr).mean() / c
        cap = atrp.rolling(self.vol_ma, min_periods=self.vol_ma // 2).quantile(self.vol_q)
        return mom.where(atrp <= cap, 0.0).fillna(0.0)


STRATEGY = TsMomentum()
