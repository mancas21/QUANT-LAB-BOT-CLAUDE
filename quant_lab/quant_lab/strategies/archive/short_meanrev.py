"""
Short-horizon mean reversion around a slow EMA, with an explicit exit and time stop.

Entry: close deviates from EMA(slow) by more than `entry_thresh` (a fraction, e.g. 0.03).
Exit:  deviation narrows inside `exit_thresh` (thesis complete) OR `max_bars` elapses.
Stop:  1% fixed (stop_pct), engine-managed.

Fixes vs v1:
  * v1 declared `exit_thresh` and never used it, and had no exit logic at all -> the engine
    held/re-entered on every bar the deviation held. exit_thresh now drives the real exit.
  * v1 computed ema_fast and never used it (fast=8 was a phantom parameter). The fast EMA
    is now used as the exit-reversion target, which is what a fast/slow pair is FOR.
  * v1's stop_distance returned a bare float (a percentage), which the engine added to a
    PRICE (`fill - s*d`), placing the stop ~1 cent from entry. stop_pct is used instead.
See specs/short_meanrev.md.
"""
import numpy as np
import pandas as pd

from engine import Strategy


class ShortMeanRevertEMA(Strategy):
    source = "short-horizon EMA deviation fade with explicit exit and time stop"

    def __init__(self, fast=8, slow=21, entry_thresh=0.03, exit_thresh=0.01, max_bars=8):
        self.fast, self.slow = fast, slow
        self.entry_thresh, self.exit_thresh = entry_thresh, exit_thresh
        self.max_bars = max_bars
        self.name = f"ShortMR_{fast}_{slow}_{entry_thresh}_{exit_thresh}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        ema_f = df["close"].ewm(span=self.fast, adjust=False).mean().to_numpy(float)
        ema_s = df["close"].ewm(span=self.slow, adjust=False).mean().to_numpy(float)

        dev = (c - ema_s) / ema_s          # signed deviation from the mean
        dev_f = (c - ema_f) / ema_f        # deviation from the fast mean

        pos, held, out = 0.0, 0, np.zeros(len(df))
        for i in range(len(df)):
            if np.isnan(dev[i]) or np.isnan(ema_f[i]) or np.isnan(ema_s[i]):
                out[i] = pos
                continue
            if pos == 0:
                if dev[i] < -self.entry_thresh:
                    pos, held = 1.0, 0
                elif dev[i] > self.entry_thresh:
                    pos, held = -1.0, 0
            else:
                held += 1
                # reverted: deviation back inside exit_thresh AND price back through fast EMA
                reverted = abs(dev[i]) < self.exit_thresh and (
                    (pos > 0 and dev_f[i] > 0) or (pos < 0 and dev_f[i] < 0))
                if reverted or held >= self.max_bars:
                    pos, held = 0.0, 0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        return None      # class-level stop_pct is the intended stop


STRATEGY = ShortMeanRevertEMA()
STRATEGY.stop_pct = 0.01