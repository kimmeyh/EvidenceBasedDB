"""Sprint 19 Manual Validation (2026-11-30, q14 = a): 41 stored reasons put a period between "NOT upgraded" and the team
lead's grade note (scripts/sprint19_settled_period.py; INTAKE_WORKFLOW.md section 82)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("settled_period", ROOT / "scripts" / "sprint19_settled_period.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.live_store
def test_no_stored_reason_runs_not_upgraded_into_a_grade_note(live_conn):
    """q14 = a. Proven red 2026-11-30: before the apply, missing() named 41 records (the 39 of q12/q13 and 2 of
    Sprint 15) and this test failed."""
    s = _script()
    assert s.missing(live_conn) == []
    joined = live_conn.execute("SELECT count(*) FROM records WHERE instr(certainty_reasons, ?) > 0",
                               (s.JOINED,)).fetchone()[0]
    # 41 at the fix (2026-11-30); each later team-lead grade adds one, written with the period (53 after Sprint 20's
    # q10 and q12, 2026-12-08), so the count only grows. missing() above is the guard.
    assert joined >= 41


def test_the_note_is_format_only():
    """The correction must not take a full read's ownership of a record (store.ingest.last_change)."""
    s = _script()
    from store.ingest import last_change
    assert last_change(f"2026-11-29 (x): first | {s.NOTE}") == "2026-11-29 (x): first"
