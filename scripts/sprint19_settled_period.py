#!/usr/bin/env python3
"""Sprint 19 Manual Validation (2026-11-30): a period between "NOT upgraded" and the team lead's grade note.

`full_read_apply.certainty` joined the reviewer's LOW reason and a SETTLED note with a space alone, so 41 stored
reasons read "... NOT upgraded Set LOW, the team lead's decision at ...": the 39 of q12 and q13 (2026-11-29) and 2
Sprint 15 Manual Validation grades (2026-11-05). It now starts the note as a new sentence; this script makes the
stored reasons match, so a re-apply still writes nothing. q14 = a (team lead, 2026-11-30). It replaces
MISSING with JOINED in `certainty_reasons` and nothing else. Each changed record gets a note carrying
FORMAT_ONLY_MARK, so the change does not take a full read's ownership of the record away
(`store.ingest.last_change`). INTAKE_WORKFLOW.md section 82.

DRY RUN BY DEFAULT; `--apply` takes a verified backup first. Idempotent: a second apply finds nothing.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from store import connect, script_paths  # noqa: E402
from store.backup import backup_before_write  # noqa: E402
from store.ingest import FORMAT_ONLY_MARK, append_updated_reason  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT, DB_PATH, EXPORT_DIR = script_paths(__file__)
TODAY = "2026-11-30"
MISSING = "NOT upgraded Set "
JOINED = "NOT upgraded. Set "
NOTE = (f"{TODAY} (Sprint 19 Manual Validation): {FORMAT_ONLY_MARK} a period added between \"NOT upgraded\" and the "
        "team lead's grade note; INTAKE_WORKFLOW.md section 82")


def missing(conn) -> list[tuple[str, str]]:
    """(id, certainty_reasons) of every record whose reason joins "NOT upgraded" to a grade note with no period."""
    rows = conn.execute("SELECT id, certainty_reasons FROM records WHERE instr(certainty_reasons, ?) > 0 ORDER BY id",
                        (MISSING,)).fetchall()
    return [(r[0], r[1]) for r in rows]


def apply_changes(conn) -> list[str]:
    log = []
    for rid, reasons in missing(conn):
        if reasons.count(MISSING) != 1 or "the team lead's decision at Sprint " not in reasons:
            raise ValueError(f"{rid}: not one team-lead grade note after \"NOT upgraded\"; correct it by hand")
        conn.execute("UPDATE records SET certainty_reasons = ? WHERE id = ?", (reasons.replace(MISSING, JOINED), rid))
        append_updated_reason(conn, rid, NOTE, TODAY)
        log.append(f"fixed {rid}")
    return log


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    conn = connect(DB_PATH)
    if "--apply" not in args:
        try:
            rows = missing(conn)
        finally:
            conn.close()
        for rid, _ in rows:
            print(f"would fix {rid}")
        print(f"{len(rows)} records. DRY RUN: nothing written. Re-run with --apply.")
        return 0
    conn.close()
    backup_before_write(DB_PATH, "Sprint 19 MV period before the team lead's grade note")
    conn = connect(DB_PATH)
    conn.execute("PRAGMA busy_timeout = 120000")
    try:
        log = apply_changes(conn)
        conn.commit()
    finally:
        conn.close()
    print(f"{len(log)} records fixed")
    print("APPLIED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
