"""
presets.py — exchange creation-screen presets for neutral futures grids.

Each venue's grid bot exposes the same core fields (pair, price range, grid count,
arithmetic/geometric type, leverage, investment, stop bounds); the presets capture
the defaults that differ. Fees are VIP-0 USDT-perp approximations — verify against
the live fee schedule before sizing real capital:

  Binance Futures Grid      maker 0.02% / taker 0.05%
  OKX Grid Bot (perp)       maker 0.02% / taker 0.05%
  Pionex Futures Gridbot    maker 0.02% / taker 0.05%

Direction "neutral" is supported by all three (long cells below the creation
price, short cells above). Spot variants of these bots cannot short — this track
mirrors the FUTURES/perp neutral grids, which is what the lab's data covers.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ExchangePreset:
    name: str
    display: str
    maker_fee_pct: float
    taker_fee_pct: float
    default_grid_type: str = "geometric"
    default_leverage: float = 3.0
    note: str = ""


PRESETS = {
    "binance": ExchangePreset(
        name="binance", display="Binance Futures Grid (Neutral)",
        maker_fee_pct=0.02, taker_fee_pct=0.05, default_grid_type="geometric",
        default_leverage=3.0,
        note="Long/Short/Neutral direction; arithmetic or geometric; "
             "stop-loss/take-profit trigger prices; auto-suggested range.",
    ),
    "okx": ExchangePreset(
        name="okx", display="OKX Grid Bot — perpetuals (Neutral)",
        maker_fee_pct=0.02, taker_fee_pct=0.05, default_grid_type="geometric",
        default_leverage=3.0,
        note="Arithmetic/geometric price range (auto or manual), grid count, "
             "investment, stop-loss price; long/short/neutral orientation.",
    ),
    "pionex": ExchangePreset(
        name="pionex", display="Pionex Futures Gridbot (Neutral)",
        maker_fee_pct=0.02, taker_fee_pct=0.05, default_grid_type="arithmetic",
        default_leverage=3.0,
        note="Neutral grid with suggested lower/upper bounds, grid count and "
             "per-grid investment; stop-loss percentage.",
    ),
}


def get_preset(name: str) -> ExchangePreset:
    key = (name or "binance").strip().lower()
    if key not in PRESETS:
        raise ValueError(f"unknown preset {name!r}; choices: {sorted(PRESETS)}")
    return PRESETS[key]
