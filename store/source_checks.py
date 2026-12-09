"""When a paper was last checked against its source: computed from its reads (F159, Sprint 20 Task B, q1 = a).

`paper_fields.checked_against_source` is written once, when the paper first reaches the "read" tier (at intake, or
by `scripts/full_read_apply.py` at a first-pass read), and no later apply updates it. Sprint 19 Manual Validation
step 3 showed `qci-applications-portfolio-optimization-on-dirac-3` "Checked against source: 2026-10-15" while its
reads held a coordinator check on 2026-11-29. The date shown is therefore computed from `paper_reads` on every view
and export, never stored (ADR-0005 A13): the newest read by the coordinator, the reader named exactly "Claude". A
subagent's read is a first pass, not a check against the source, so it never moves the date. The stored field stays
as the record of the first check and is shown under its own label.
"""
from __future__ import annotations

import sqlite3

COORDINATOR = "Claude"
COMPUTED_FROM = "paper_reads: the newest read by the coordinator (reader 'Claude'); computed on every view and export"


def newest_coordinator_read(conn: sqlite3.Connection, record_id: str) -> dict | None:
    """The paper's newest coordinator read as {read_on, extent, detail}, or None. Two reads on one day: the last in
    the export's order (extent, then detail), never the rowid, which a rebuild from the export changes (the
    round-trip tests went red on a rowid tie-break, 2026-12-04)."""
    row = conn.execute("SELECT read_on, extent, detail FROM paper_reads WHERE record_id = ? AND reader = ? "
                       "ORDER BY read_on DESC, extent DESC, detail DESC LIMIT 1", (record_id, COORDINATOR)).fetchone()
    return None if row is None else {"read_on": row[0], "extent": row[1], "detail": row[2]}


def newest_coordinator_reads(conn: sqlite3.Connection) -> dict[str, dict]:
    """newest_coordinator_read for every paper at once (the export's form)."""
    out: dict[str, dict] = {}
    for rid, read_on, extent, detail in conn.execute(
            "SELECT record_id, read_on, extent, detail FROM paper_reads WHERE reader = ? "
            "ORDER BY record_id, read_on, extent, detail", (COORDINATOR,)):
        out[rid] = {"read_on": read_on, "extent": extent, "detail": detail}  # the last row per paper wins
    return out


def shown(read: dict | None) -> str:
    """The "Checked against source" line's value."""
    if read is None:
        return "no check by the coordinator recorded in the paper's reads"
    head = f"{read['read_on']}, {COORDINATOR}, {read['extent']}"
    return f"{head}: {read['detail']}" if read.get("detail") else head  # no trailing colon when a read has no detail
