"""
PLACEHOLDER strategies used only to prove the plumbing works. They are NOT from your
collection. Replace/add files here: one .py per source strategy, each exposing either
STRATEGY = <instance> or STRATEGIES = [<instances>]. Keep the matching spec in specs/.
"""
import numpy as np
import pandas as pd

from engine import Strategy


class SmaCross(Strategy):
    source = "placeholder (textbook)"

    def __init__(self, fast=20, slow=50):
        self.fast, self.slow = fast, slow
        self.name = f"SMA_cross_{fast}_{slow}"

    def signals(self, df):
        f = df["close"].rolling(self.fast).mean()
        s = df["close"].rolling(self.slow).mean()
        return pd.Series(np.where(f > s, 1.0, np.where(f < s, -1.0, 0.0)), index=df.index).where(s.notna(), 0.0)


class DonchianBreakout(Strategy):
    source = "placeholder (textbook)"
    allow_short = False

    def __init__(self, entry=20, exit_=10, stop_pct=0.03):
        self.entry, self.exit_, self.stop_pct = entry, exit_, stop_pct
        self.name = f"Donchian_{entry}_{exit_}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        hi = df["high"].rolling(self.entry).max().shift(1).to_numpy()   # prior bars only
        lo = df["low"].rolling(self.exit_).min().shift(1).to_numpy()
        pos, out = 0.0, np.zeros(len(df))
        for i in range(len(df)):
            if pos == 0 and not np.isnan(hi[i]) and c[i] > hi[i]:
                pos = 1.0
            elif pos == 1 and not np.isnan(lo[i]) and c[i] < lo[i]:
                pos = 0.0
            out[i] = pos
        return pd.Series(out, index=df.index)


STRATEGIES = [SmaCross(20, 50), DonchianBreakout(20, 10, 0.03)]
