"""Sprint 19 q10 = a (team lead, 2026-11-29): Sprint 18's 28 groups name the prompt they ran under, in the store and
in their review files (scripts/sprint19_q10_reader_correction.py; INTAKE_WORKFLOW.md section 82)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("q10", ROOT / "scripts" / "sprint19_q10_reader_correction.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.live_store
def test_every_wrong_note_carries_its_correction_and_no_read_row_names_sprint15(live_conn):
    """Proven red 2026-11-30: before the apply, 2,715 notes and 30 read rows were due. With notes_due's exclusion
    of a corrected record removed (INJECTED), every corrected record was due again, and this test failed. The rows
    a re-apply writes are guarded by test_full_read_apply's re-apply tests: with the correction left out of
    read_detail (INJECTED), the re-apply rewrote the 30 read rows and those tests went red."""
    q10 = _script()
    assert q10.notes_due(live_conn) == []
    assert q10.reads_due(live_conn, q10.corrected_reviews()) == []
    wrong = live_conn.execute("SELECT count(*) FROM paper_reads WHERE reader = ? AND read_on = ?",
                              (q10.review.S15_READER, q10.APPLIED_ON)).fetchone()[0]
    assert wrong == 0
    fixed = live_conn.execute("SELECT count(*) FROM paper_reads WHERE reader = ? AND read_on = ? AND instr(detail, ?)",
                              (q10.review.S18_READER, q10.APPLIED_ON, "reader and tag corrected 2026-11-30")
                              ).fetchone()[0]
    assert fixed == 30


def test_the_note_is_format_only_and_names_both_prompts():
    """The correction must not take a full read's ownership of a record (store.ingest.last_change)."""
    q10 = _script()
    from store.ingest import last_change
    assert last_change(f"2026-11-21 (x): first | {q10.NOTE}") == "2026-11-21 (x): first"
    assert "sprint15_f114_reads" in q10.NOTE and "sprint18_f114_reads" in q10.NOTE
