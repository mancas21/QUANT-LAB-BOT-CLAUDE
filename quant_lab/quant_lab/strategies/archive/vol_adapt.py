"""
Volatility-regime-filtered Bollinger mean reversion.

Entry: close pierces the band AND current ATR sits inside a calm regime
       (ATR below its own trailing `vol_quant` quantile) -- extremes are exactly when
       band-piercing is most likely to be a continuation, not a reversion.
Exit:  mid-band reversion or a time stop, same state machine as MeanRevertBB.
Stop:  stop_mult x ATR, engine-managed.

Fixes vs v1:
  * v1 computed `atr = tr.rolling(vol_len).quantile(vol_quant)` and then compared THAT
    series to `atr.rolling(vol_len).quantile(0.9)` -- a quantile of a quantile. The regime
    filter was meaningless. Now the regime is the current ATR vs its trailing quantile.
  * v1 had a dead `vol_ratio = (atr / c) / atr` line (cancels to 1/c) and dead `max_pos`
    / `vol_thresh` params. `max_pos` is REMOVED, not implemented: engine._signals applies
    np.sign() to the signal vector, so fractional position sizing is unrepresentable in
    this framework. The spec is corrected to match rather than the code to match the spec.
  * v1 had no exit logic -> stateless re-entry on every bar the condition held.
See specs/vol_adapt.md.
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


class VolAdaptMeanRevert(Strategy):
    source = "band mean reversion gated by a calm-volatility regime (crypto perps)"

    def __init__(self, bb_len=20, bb_std=2.0, vol_len=720, vol_quant=0.8,
                 exit_bars=5, atr_len=14, stop_mult=3.0):
        self.bb_len, self.bb_std = bb_len, bb_std
        self.vol_len, self.vol_quant = vol_len, vol_quant
        self.exit_bars, self.atr_len, self.stop_mult = exit_bars, atr_len, stop_mult
        self.name = f"VolAdapt_{bb_len}_{bb_std}_{vol_len}_{int(vol_quant*100)}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        ma = df["close"].rolling(self.bb_len).mean()
        sd = df["close"].rolling(self.bb_len).std()
        upper = (ma + self.bb_std * sd).to_numpy(float)
        lower = (ma - self.bb_std * sd).to_numpy(float)
        mid = ma.to_numpy(float)

        atr = _atr(df, self.atr_len)
        vol_cap = atr.rolling(self.vol_len, min_periods=self.vol_len // 2) \
                    .quantile(self.vol_quant).to_numpy(float)
        a = atr.to_numpy(float)
        calm = np.where(np.isnan(vol_cap), False, a <= vol_cap)

        pos, held, out = 0.0, 0, np.zeros(len(df))
        for i in range(len(df)):
            if np.isnan(lower[i]) or np.isnan(upper[i]) or np.isnan(mid[i]):
                out[i] = pos
                continue
            if pos == 0:
                if calm[i] and c[i] < lower[i]:
                    pos, held = 1.0, 0
                elif calm[i] and c[i] > upper[i]:
                    pos, held = -1.0, 0
            else:
                held += 1
                if (pos > 0 and c[i] >= mid[i]) or (pos < 0 and c[i] <= mid[i]) \
                        or held >= self.exit_bars:
                    pos, held = 0.0, 0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        return self.stop_mult * _atr(df, self.atr_len)


STRATEGY = VolAdaptMeanRevert()