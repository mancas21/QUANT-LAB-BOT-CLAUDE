"""
ledger.py — measurement-integrity audit layer over recorder.py's verdicts DB.

Vendored discipline from trading-engines scanner-engine (recorder.py rules):
  * forward_return is stored RAW; direction adjustment is derived at audit
    time (recorder.DIRECTED_RETURN_SQL) — never baked in at write time.
  * direction = 0 rows are retained as observations but structurally excluded
    from expectancy (the SQL CASE yields NULL for them).
  * rows whose fill venue is unknown/untrusted (price_basis_ok = 0 or
    ref_venue IS NULL) are likewise excluded — they measure a venue spread,
    not a signal.
  * an outcome from an unclosed bar is refused at write time.
  * no conclusion without significance: a pair is flagged only when
    n >= 50 AND |t| >= 1.65 (mean and t must agree in sign).

This module adds the audit-time expectancy math on top of the vendored
recorder (which owns storage/schema/guards). Research only.
"""
from __future__ import annotations

import math
import sqlite3

import recorder as RC

MIN_N = 50
T_CRIT = 1.65


def record_observation(db: sqlite3.Connection, pair: str, ts: float, direction: int,
                       horizon_bars: int, fill_price: float | None = None,
                       venues_live: int = 1, ref_venue: str | None = None,
                       price_basis_ok: bool = True, bar_closed: bool = True,
                       rules_met=(), rules_unevaluable: tuple = ()) -> int:
    """Record one observation (unresolved). Raises on an unclosed bar."""
    return RC.record_verdict(
        db, pair=pair, ts=float(ts), direction=int(direction),
        forward_return=None, horizon_bars=int(horizon_bars),
        fill_price=fill_price, venues_live=int(venues_live),
        rules_met=list(rules_met), rules_unevaluable=list(rules_unevaluable),
        score=0, bar_closed=bool(bar_closed), ref_venue=ref_venue,
        price_basis_ok=bool(price_basis_ok),
    )


def resolve_observation(db: sqlite3.Connection, row_id: int,
                        forward_return_raw: float, exit_close_ms: int) -> None:
    """Score a recorded row with the RAW forward return (never pre-adjusted).

    The exit bar must close strictly after the observation ts — scoring
    against a bar that contains (or precedes) the decision invents the move.
    """
    with RC._guard(db):
        row = db.execute("SELECT ts FROM verdicts WHERE id = ?", (int(row_id),)).fetchone()
        if row is None:
            raise ValueError(f"no verdict row id={row_id}")
        if exit_close_ms / 1000.0 <= float(row[0]):
            raise ValueError(
                "exit bar closes at/before the observation ts: outcome would "
                "come from an unclosed/containing bar")
        db.execute(
            "UPDATE verdicts SET resolved = 1, forward_return = ?, exit_close_ms = ? "
            "WHERE id = ?",
            (float(forward_return_raw), int(exit_close_ms), int(row_id)),
        )
        db.commit()


def directed_returns(db: sqlite3.Connection, pair: str | None = None) -> list[tuple[str, float]]:
    """(pair, directed_return) rows that may enter expectancy math.

    Uses recorder.DIRECTED_RETURN_SQL verbatim: resolved, non-null forward
    return, direction != 0, sound price basis, known ref venue.
    """
    sql = f"SELECT pair, directed_return FROM ({RC.DIRECTED_RETURN_SQL})"
    with RC._guard(db):
        rows = db.execute(sql).fetchall()
    return [(p, float(v)) for p, v in rows if pair is None or p == pair]


def _stats(vals: list[float]) -> dict:
    n = len(vals)
    if n == 0:
        return dict(n=0, mean=None, sd=None, t=None, verdict="no_data")
    mean = sum(vals) / n
    if n < 2:
        return dict(n=n, mean=mean, sd=None, t=None, verdict="inconclusive")
    var = sum((v - mean) ** 2 for v in vals) / (n - 1)
    sd = math.sqrt(var)
    t = mean / (sd / math.sqrt(n)) if sd > 0 else None
    if sd == 0:
        verdict = "inconclusive"
    elif mean < 0 and n >= MIN_N and t is not None and t <= -T_CRIT:
        verdict = "suppress"            # measured loser, significant
    elif mean > 0 and n >= MIN_N and t is not None and t >= T_CRIT:
        verdict = "edge_candidate"      # measured winner, significant
    elif mean == 0:
        verdict = "inconclusive"
    else:
        verdict = "inconclusive"
    return dict(n=n, mean=mean, sd=sd, t=t, verdict=verdict)


def audit_pair(db: sqlite3.Connection, pair: str) -> dict:
    vals = [v for _, v in directed_returns(db, pair)]
    with RC._guard(db):
        total_resolved = db.execute(
            "SELECT COUNT(*) FROM verdicts WHERE pair = ? AND resolved = 1 "
            "AND forward_return IS NOT NULL", (pair,)).fetchone()[0]
    st = _stats(vals)
    st.update(pair=pair, excluded=int(total_resolved) - st["n"])
    return st


def audit(db: sqlite3.Connection) -> dict[str, dict]:
    pairs = sorted({p for p, _ in directed_returns(db)})
    with RC._guard(db):
        pairs += [r[0] for r in db.execute(
            "SELECT DISTINCT pair FROM verdicts WHERE resolved = 1 "
            "AND forward_return IS NOT NULL").fetchall()
            if r[0] not in pairs]
    return {p: audit_pair(db, p) for p in pairs}
