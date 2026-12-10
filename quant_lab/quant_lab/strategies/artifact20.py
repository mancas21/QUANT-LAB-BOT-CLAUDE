"""
artifact20.py — the 20 strategy specs from the Claude artifact
"20-Strategy Backtest — Synthetic SOL/USDC" (2026-12-10), ported to this lab and
run on REAL data. Source: https://claude.ai/code/artifact/05d8103d-9955-4bc0-816f-08e754ea5d7e

The artifact's numbers come from a SEEDED SYNTHETIC SOL/USDC 1h tape (4320 bars,
B&H -41.8%) — a methodology demo, not live evidence. This port tests the same rule
sets on real Binance data inside the lab engine.

Deviations from the artifact (engine constraints, documented in specs/artifact20.md):
  * Sizing: artifact uses 1% equity risk/trade vs stop distance, notional <= 3x.
    This engine is sign-only at 100% notional, 1x. Rankings are only comparable
    within lab runs, never against the artifact's numbers.
  * Supertrend / Parabolic SAR: artifact uses the line itself as a trailing stop.
    This engine sets stops fixed at entry, so these use the artifact's own
    risk-distance (2x ATR14) as a fixed stop + line-flip signal exits.
  * All 20 are long-only in the artifact specs; preserved here (allow_short=False).
  * ATR(14) is the simple rolling mean of true range (lab convention), except
    Supertrend/ADX/DI/RSI which use Wilder smoothing as is standard for them.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine import Strategy


# ---------------------------------------------------------------- helpers ---- #

def _atr_sma(df, n=14):
    c = df["close"]
    tr = pd.concat([df["high"] - df["low"], (df["high"] - c.shift()).abs(),
                    (df["low"] - c.shift()).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def _atr_wilder(df, n=14):
    c = df["close"]
    tr = pd.concat([df["high"] - df["low"], (df["high"] - c.shift()).abs(),
                    (df["low"] - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()


def _rsi_wilder(close, n=14):
    d = close.diff()
    ag = d.clip(lower=0).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    al = (-d).clip(lower=0).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = ag / al.replace(0.0, np.nan)
    out = 100.0 - 100.0 / (1.0 + rs)
    return out.where(~((al == 0.0) & (ag > 0.0)), 100.0)


def _adx_di(df, n=14):
    h, l, c = df["high"], df["low"], df["close"]
    up = h.diff()
    dn = -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), np.asarray(up, float), 0.0),
                    index=df.index).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    mdm = pd.Series(np.where((dn > up) & (dn > 0), np.asarray(dn, float), 0.0),
                    index=df.index).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    atr_ = _atr_wilder(df, n)
    pdi = 100.0 * pdm / atr_
    mdi = 100.0 * mdm / atr_
    dx = 100.0 * (pdi - mdi).abs() / (pdi + mdi).replace(0.0, np.nan)
    adx = dx.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    return adx, pdi, mdi


def _ema(s, span):
    return s.ewm(span=span, adjust=False).mean()


def _cross_up(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    out = np.zeros(len(a), bool)
    out[1:] = np.isfinite(a[1:]) & np.isfinite(b[1:]) & np.isfinite(a[:-1]) & np.isfinite(b[:-1]) \
        & (a[1:] > b[1:]) & (a[:-1] <= b[:-1])
    return out


def _cross_dn(a, b):
    return _cross_up(b, a)


def _sm(entry, exit_):
    """Long-only state machine: enter on entry while flat, exit on exit while long."""
    pos, out = 0.0, np.zeros(len(entry))
    for i in range(len(entry)):
        if pos == 0 and entry[i]:
            pos = 1.0
        elif pos == 1 and exit_[i]:
            pos = 0.0
        out[i] = pos
    return out


def _session_vwap(df):
    tp = (df["high"] + df["low"] + df["close"]) / 3.0
    v = df["volume"]
    grp = df.index.normalize()
    num = (tp * v).groupby(grp).cumsum()
    den = v.groupby(grp).cumsum()
    return num / den.replace(0.0, np.nan)


class Artifact20Base(Strategy):
    allow_short = False

    def stop_distance(self, df):
        return 2.0 * _atr_sma(df, 14)


# ------------------------------------------------------------------ STRAT-01 #
class EmaCrossTrend(Artifact20Base):
    source = "artifact STRAT-01 (synthetic SOL/USDC screen)"
    name = "A20_01_EMA9_21_EMA200"

    def signals(self, df):
        f = _ema(df["close"], 9)
        s = _ema(df["close"], 21)
        t = _ema(df["close"], 200)
        entry = _cross_up(f, s) & (df["close"] > t).fillna(False).to_numpy()
        exit_ = _cross_dn(f, s)
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-02 #
class Supertrend20(Artifact20Base):
    source = "artifact STRAT-02 (synthetic SOL/USDC screen)"
    name = "A20_02_Supertrend10_3"

    def signals(self, df):
        atr = _atr_wilder(df, 10).to_numpy()
        hl2 = ((df["high"] + df["low"]) / 2.0).to_numpy()
        c = df["close"].to_numpy(float)
        n = len(df)
        ub = hl2 + 3.0 * atr
        lb = hl2 - 3.0 * atr
        fub = np.full(n, np.nan)
        flb = np.full(n, np.nan)
        trend_up = np.ones(n, bool)
        valid = np.where(np.isfinite(atr))[0]
        if len(valid) == 0:
            return pd.Series(np.zeros(n), index=df.index)
        i0 = int(valid[0])
        fub[i0], flb[i0] = ub[i0], lb[i0]
        trend_up[i0] = c[i0] >= hl2[i0]
        trend_up[:i0] = trend_up[i0]
        for i in range(i0 + 1, n):
            if np.isnan(atr[i]) or np.isnan(ub[i]):
                trend_up[i] = trend_up[i - 1]
                fub[i], flb[i] = fub[i - 1], flb[i - 1]
                continue
            fub[i] = ub[i] if (ub[i] < fub[i - 1] or c[i - 1] > fub[i - 1]) else fub[i - 1]
            flb[i] = lb[i] if (lb[i] > flb[i - 1] or c[i - 1] < flb[i - 1]) else flb[i - 1]
            if c[i] > fub[i - 1]:
                trend_up[i] = True
            elif c[i] < flb[i - 1]:
                trend_up[i] = False
            else:
                trend_up[i] = trend_up[i - 1]
        flip_up = np.zeros(n, bool)
        flip_dn = np.zeros(n, bool)
        flip_up[1:] = trend_up[1:] & ~trend_up[:-1] & np.isfinite(atr[1:])
        flip_dn[1:] = ~trend_up[1:] & trend_up[:-1] & np.isfinite(atr[1:])
        return pd.Series(_sm(flip_up, flip_dn), index=df.index)


# ------------------------------------------------------------------ STRAT-03 #
class Donchian20(Artifact20Base):
    source = "artifact STRAT-03 (synthetic SOL/USDC screen)"
    name = "A20_03_Donchian20_10"

    def signals(self, df):
        hi = df["high"].rolling(20).max().shift(1)
        lo = df["low"].rolling(10).min().shift(1)
        c = df["close"]
        entry = (c > hi).fillna(False).to_numpy()
        exit_ = (c < lo).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-04 #
class AdxDiCross(Artifact20Base):
    source = "artifact STRAT-04 (synthetic SOL/USDC screen)"
    name = "A20_04_ADX25_DICross"

    def signals(self, df):
        adx, pdi, mdi = _adx_di(df, 14)
        entry = _cross_up(pdi, mdi) & (adx > 25).fillna(False).to_numpy()
        exit_ = _cross_dn(pdi, mdi) | (adx < 20).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-05 #
class ParabolicSar20(Artifact20Base):
    source = "artifact STRAT-05 (synthetic SOL/USDC screen)"
    name = "A20_05_ParabolicSAR"

    def signals(self, df):
        h = df["high"].to_numpy(float)
        l = df["low"].to_numpy(float)
        c = df["close"].to_numpy(float)
        n = len(df)
        sar = np.full(n, np.nan)
        long_trend = c[1] > c[0] if n > 1 else True
        ep = h[1] if n > 1 and long_trend else (l[1] if n > 1 else c[0])
        af = 0.02
        sar[1] = l[1] if long_trend else h[1]
        for i in range(2, n):
            prev = sar[i - 1]
            cur = prev + af * (ep - prev)
            if long_trend:
                cur = min(cur, l[i - 1], l[i - 2])
                if l[i] < cur:
                    long_trend = False
                    cur = ep
                    ep = l[i]
                    af = 0.02
                elif h[i] > ep:
                    ep = h[i]
                    af = min(af + 0.02, 0.2)
            else:
                cur = max(cur, h[i - 1], h[i - 2])
                if h[i] > cur:
                    long_trend = True
                    cur = ep
                    ep = h[i]
                    af = 0.02
                elif l[i] < ep:
                    ep = l[i]
                    af = min(af + 0.02, 0.2)
            sar[i] = cur
        flip_up = np.zeros(n, bool)
        flip_dn = np.zeros(n, bool)
        below = c < sar
        flip_up[1:] = ~below[1:] & below[:-1]
        flip_dn[1:] = below[1:] & ~below[:-1]
        flip_up[0] = flip_dn[0] = False
        return pd.Series(_sm(flip_up, flip_dn), index=df.index)


# ------------------------------------------------------------------ STRAT-06 #
class RsiMeanRev(Artifact20Base):
    source = "artifact STRAT-06 (synthetic SOL/USDC screen)"
    name = "A20_06_RSI14_MR"

    def signals(self, df):
        r = _rsi_wilder(df["close"], 14)
        entry = (r < 30).fillna(False).to_numpy()
        exit_ = (r > 70).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-07 #
class BollingerReversion(Artifact20Base):
    source = "artifact STRAT-07 (synthetic SOL/USDC screen)"
    name = "A20_07_BB20_2_MR"

    def signals(self, df):
        mid = df["close"].rolling(20).mean()
        sd = df["close"].rolling(20).std()
        lower = mid - 2.0 * sd
        entry = (df["close"] < lower).fillna(False).to_numpy()
        exit_ = (df["close"] > mid).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-08 #
class ZScoreReversion(Artifact20Base):
    source = "artifact STRAT-08 (synthetic SOL/USDC screen)"
    name = "A20_08_ZScore20"

    def signals(self, df):
        m = df["close"].rolling(20).mean()
        sd = df["close"].rolling(20).std()
        z = (df["close"] - m) / sd.replace(0.0, np.nan)
        entry = (z < -2).fillna(False).to_numpy()
        exit_ = (z > 0).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ------------------------------------------------------------------ STRAT-09 #
class StochasticCross(Artifact20Base):
    source = "artifact STRAT-09 (synthetic SOL/USDC screen)"
    name = "A20_09_Stochastic14"

    def signals(self, df):
        lo = df["low"].rolling(14).min()
        hi = df["high"].rolling(14).max()
        k = 100.0 * (df["close"] - lo) / (hi - lo).replace(0.0, np.nan)
        d = k.rolling(3).mean()
        entry = _cross_up(k, d) & (k < 20).fillna(False).to_numpy() & (d < 20).fillna(False).to_numpy()
        exit_ = _cross_dn(k, d) & (k > 80).fillna(False).to_numpy() & (d > 80).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-10 #
class WilliamsReversion(Artifact20Base):
    source = "artifact STRAT-10 (synthetic SOL/USDC screen)"
    name = "A20_10_WilliamsR14"

    def signals(self, df):
        lo = df["low"].rolling(14).min()
        hi = df["high"].rolling(14).max()
        wr = -100.0 * (hi - df["close"]) / (hi - lo).replace(0.0, np.nan)
        entry = _cross_up(wr, pd.Series(-80.0, index=df.index))
        exit_ = (wr > -20).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-11 #
class KeltnerFade(Artifact20Base):
    source = "artifact STRAT-11 (synthetic SOL/USDC screen)"
    name = "A20_11_KeltnerFade"

    def signals(self, df):
        mid = _ema(df["close"], 20)
        atr = _atr_sma(df, 14)
        lower = mid - 1.5 * atr
        entry = (df["close"] < lower).fillna(False).to_numpy()
        exit_ = (df["close"] > mid).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-12 #
class SqueezeBreakout(Artifact20Base):
    source = "artifact STRAT-12 (synthetic SOL/USDC screen)"
    name = "A20_12_BBKC_Squeeze"

    def signals(self, df):
        mid = df["close"].rolling(20).mean()
        sd = df["close"].rolling(20).std()
        bb_up, bb_dn = mid + 2.0 * sd, mid - 2.0 * sd
        ema20 = _ema(df["close"], 20)
        atr = _atr_sma(df, 14)
        kc_up, kc_dn = ema20 + 1.5 * atr, ema20 - 1.5 * atr
        inside_prev = ((bb_up < kc_up) & (bb_dn > kc_dn)).shift(1).fillna(False)
        mom4 = df["close"] > df["close"].shift(4)
        hi20 = df["high"].rolling(20).max().shift(1)
        entry = (inside_prev & mom4 & (df["close"] > hi20)).fillna(False).to_numpy()
        exit_ = (~mom4).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-13 #
class AtrExpansionBreakout(Artifact20Base):
    source = "artifact STRAT-13 (synthetic SOL/USDC screen)"
    name = "A20_13_ATRExpansion"

    def signals(self, df):
        atr = _atr_sma(df, 14)
        base = atr.rolling(50).mean()
        hi10 = df["high"].rolling(10).max().shift(1)
        entry = ((atr > 1.5 * base) & (df["close"] > hi10)).fillna(False).to_numpy()
        exit_ = (atr < base).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-14 #
class VwapVolBreakout(Artifact20Base):
    source = "artifact STRAT-14 (synthetic SOL/USDC screen)"
    name = "A20_14_VWAPVolSpike"

    def signals(self, df):
        vwap = _session_vwap(df)
        vol_ok = df["volume"] > 2.0 * df["volume"].rolling(20).mean()
        hi5 = df["high"].rolling(5).max().shift(1)
        entry = ((df["close"] > vwap) & vol_ok & (df["close"] > hi5)).fillna(False).to_numpy()
        exit_ = (df["close"] < vwap).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-15 #
class OpeningRangeBreakout(Artifact20Base):
    source = "artifact STRAT-15 (synthetic SOL/USDC screen)"
    name = "A20_15_OpeningRange"

    def signals(self, df):
        day = df.index.normalize()
        first2h = df.index.hour < 2
        or_hi = df["high"].where(first2h).groupby(day).transform("max")
        or_lo = df["low"].where(first2h).groupby(day).transform("min")
        after = ~first2h
        entry = (after & (df["close"] > or_hi)).fillna(False).to_numpy()
        exit_ = (df["close"] < or_lo).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)

    def stop_distance(self, df):
        # Structural stop: distance from signal-bar close to the day's OR low
        day = df.index.normalize()
        first2h = df.index.hour < 2
        or_lo = df["low"].where(first2h).groupby(day).transform("min")
        return (df["close"] - or_lo).clip(lower=0.001)


# ----------------------------------------------------------------- STRAT-16 #
class MacdRsiConfirm(Artifact20Base):
    source = "artifact STRAT-16 (synthetic SOL/USDC screen)"
    name = "A20_16_MACDHist_RSI"

    def signals(self, df):
        macd = _ema(df["close"], 12) - _ema(df["close"], 26)
        hist = macd - _ema(macd, 9)
        r = _rsi_wilder(df["close"], 14)
        entry = _cross_up(hist, pd.Series(0.0, index=df.index)) \
            & (r < 55).fillna(False).to_numpy() & (r > r.shift(1)).fillna(False).to_numpy()
        exit_ = _cross_dn(hist, pd.Series(0.0, index=df.index))
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-17 #
class VwapEmaCross(Artifact20Base):
    source = "artifact STRAT-17 (synthetic SOL/USDC screen)"
    name = "A20_17_VWAP_EMA_Cross"

    def signals(self, df):
        f, s = _ema(df["close"], 9), _ema(df["close"], 21)
        vwap = _session_vwap(df)
        entry = _cross_up(f, s) & (df["close"] > vwap).fillna(False).to_numpy()
        exit_ = _cross_dn(f, s) | (df["close"] < vwap).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-18 #
class IchimokuBreakout(Artifact20Base):
    source = "artifact STRAT-18 (synthetic SOL/USDC screen)"
    name = "A20_18_Ichimoku"

    def signals(self, df):
        tenkan = (df["low"].rolling(9).min() + df["high"].rolling(9).max()) / 2.0
        kijun = (df["low"].rolling(26).min() + df["high"].rolling(26).max()) / 2.0
        senkou_a = ((tenkan + kijun) / 2.0).shift(26)
        senkou_b = ((df["low"].rolling(52).min() + df["high"].rolling(52).max()) / 2.0).shift(26)
        cloud_top = pd.concat([senkou_a, senkou_b], axis=1).max(axis=1)
        entry = ((df["close"] > cloud_top) & (tenkan > kijun)).fillna(False).to_numpy()
        exit_ = (df["close"] < cloud_top).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-19 #
class CvdProxyBreakout(Artifact20Base):
    source = "artifact STRAT-19 (synthetic SOL/USDC screen)"
    name = "A20_19_CVDProxy"

    def signals(self, df):
        delta = df["volume"] * np.sign(df["close"] - df["open"])
        proxy5 = delta.rolling(5).sum()
        hi10 = df["high"].rolling(10).max().shift(1)
        entry = ((proxy5 > 0) & (df["close"] > hi10)).fillna(False).to_numpy()
        exit_ = (proxy5 < 0).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


# ----------------------------------------------------------------- STRAT-20 #
class MtfRsiMacd(Artifact20Base):
    source = "artifact STRAT-20 (synthetic SOL/USDC screen)"
    name = "A20_20_MTF_RSI_MACD"

    def signals(self, df):
        r = _rsi_wilder(df["close"], 14)
        # 4h MACD histogram from completed 4h blocks only (causal alignment):
        # block = floor4h(close); MACD on block closes; a 1h bar may use a block
        # only once that block has ENDED (block_start + 4h <= bar open time).
        blocks = df.index.floor("4h")
        agg_close = df["close"].groupby(blocks).last()
        macd = _ema(agg_close, 12) - _ema(agg_close, 26)
        hist4 = macd - _ema(macd, 9)
        ends = agg_close.index + pd.Timedelta(hours=4)
        idx = np.searchsorted(ends.to_numpy(), df.index.to_numpy(), side="right") - 1
        hvals = hist4.to_numpy()
        hist_now = np.where(idx >= 0, hvals[np.clip(idx, 0, len(hvals) - 1)], np.nan)
        hist_now = np.where(idx >= 0, hist_now, np.nan)
        entry = ((r < 40) & (r > r.shift(1)) & (hist_now > 0)).fillna(False).to_numpy()
        exit_ = (r > 60).fillna(False).to_numpy()
        return pd.Series(_sm(entry, exit_), index=df.index)


STRATEGIES = [
    EmaCrossTrend(), Supertrend20(), Donchian20(), AdxDiCross(), ParabolicSar20(),
    RsiMeanRev(), BollingerReversion(), ZScoreReversion(), StochasticCross(),
    WilliamsReversion(), KeltnerFade(), SqueezeBreakout(), AtrExpansionBreakout(),
    VwapVolBreakout(), OpeningRangeBreakout(), MacdRsiConfirm(), VwapEmaCross(),
    IchimokuBreakout(), CvdProxyBreakout(), MtfRsiMacd(),
]
