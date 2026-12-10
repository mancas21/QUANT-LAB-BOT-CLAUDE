"""
MACD momentum trend following with a long-MA regime filter.

Entry: MACD crosses its signal line in the direction of the long-MA regime, and that
       regime has been intact for `lookback` consecutive bars (confirmation).
Exit:  opposite MACD cross, OR price closes back through the long MA.
Stop:  stop_mult x ATR(14), engine-managed.

Fixes vs v1:
  * v1 compared MACD LEVELS (macd > sig_line) instead of CROSSES, so it held a position
     for as long as the relation was true and re-entered on nearly every bar (23k trades
     on 5m). This version trades the cross event only.
  * v1 declared `lookback` and never used it; it now gates entries on regime persistence.
  * v1 had no exit logic; exits are now explicit.
See specs/momentum_trend.md.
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


def _held(mask: np.ndarray, k: int) -> np.ndarray:
    """True where mask has been True for k consecutive bars (trailing, no lookahead)."""
    out = np.zeros(len(mask), bool)
    run = 0
    for i, m in enumerate(mask):
        run = run + 1 if m else 0
        out[i] = run >= k
    return out


class MomentumTrend(Strategy):
    source = "MACD cross + long-MA regime filter, crypto perps adaptation"

    def __init__(self, fast=12, slow=26, signal=9, ma_length=50, lookback=3,
                 atr_len=14, stop_mult=3.0):
        self.fast, self.slow, self.signal = fast, slow, signal
        self.ma_length, self.lookback = ma_length, lookback
        self.atr_len, self.stop_mult = atr_len, stop_mult
        self.name = f"MomTrend_{fast}_{slow}_{ma_length}_{lookback}"

    def signals(self, df):
        c = df["close"].to_numpy(float)
        ema_f = df["close"].ewm(span=self.fast, adjust=False).mean()
        ema_s = df["close"].ewm(span=self.slow, adjust=False).mean()
        macd = ema_f - ema_s
        sig_line = macd.ewm(span=self.signal, adjust=False).mean()

        ma = df["close"].rolling(self.ma_length).mean().to_numpy(float)

        bull = (macd > sig_line).fillna(False).to_numpy()
        bear = (macd < sig_line).fillna(False).to_numpy()
        up = c > ma          # price above long MA
        dn = c < ma

        # cross events (previous bar's relation differs from this bar's)
        m, sl = macd.to_numpy(float), sig_line.to_numpy(float)
        cross_up = np.zeros(len(df), bool)
        cross_dn = np.zeros(len(df), bool)
        ok = ~np.isnan(m) & ~np.isnan(sl)
        cross_up[1:] = ok[1:] & ok[:-1] & (m[1:] > sl[1:]) & (m[:-1] <= sl[:-1])
        cross_dn[1:] = ok[1:] & ok[:-1] & (m[1:] < sl[1:]) & (m[:-1] >= sl[:-1])

        # regime must have persisted `lookback` bars for the cross to count
        long_ok = cross_up & _held(up, self.lookback)
        short_ok = cross_dn & _held(dn, self.lookback)
        # exits do NOT require persistence -- they are risk reductions, not new ideas
        exit_long = cross_dn | (~np.isnan(ma) & ~up)
        exit_short = cross_up | (~np.isnan(ma) & ~dn)

        pos, out = 0.0, np.zeros(len(df))
        for i in range(len(df)):
            if pos == 0:
                if long_ok[i]:
                    pos = 1.0
                elif short_ok[i]:
                    pos = -1.0
            elif pos > 0 and exit_long[i]:
                pos = 0.0
            elif pos < 0 and exit_short[i]:
                pos = 0.0
            out[i] = pos
        return pd.Series(out, index=df.index)

    def stop_distance(self, df):
        return self.stop_mult * _atr(df, self.atr_len)


STRATEGY = MomentumTrend()