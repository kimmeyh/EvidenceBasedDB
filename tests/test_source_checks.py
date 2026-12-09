"""F159 (Sprint 20 Task B, q1 = a, ADR-0005 A13): a paper's "Checked against source" is computed from its newest
coordinator read, in the view and in the export, and the stored field is shown as the first check only.

Sprint 19 Manual Validation step 3 showed `qci-applications-portfolio-optimization-on-dirac-3` "Checked against
source: 2026-10-15" while its reads held a coordinator check on 2026-11-29."""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from store import create_store, source_checks  # noqa: E402
from store.export import export_class  # noqa: E402
from store.ingest import PaperRecord, insert_paper  # noqa: E402
import view  # noqa: E402

PAPER = "p-checked-twice"


@pytest.fixture
def conn(tmp_path):
    conn = create_store(tmp_path / "t.db")
    insert_paper(conn, PaperRecord(
        id=PAPER, value="A paper checked twice", tier="read",
        citation="Tester, T., \"A paper checked twice\", 2026", citation_origin="api", citation_source="replay",
        access="arXiv:0000.00003", disposition="fixture", context="qml",
        checked_against_source="2026-10-15, Claude, the opening and every quoted passage",
        reads=[("Claude", "2026-10-15", "partial", "the opening and every quoted passage"),
               ("Claude", "2026-11-29", "partial", "every quote checked against the source by script"),
               ("Claude Sonnet 5.5 (F114 local reader)", "2026-12-01", "full", "")]))
    conn.commit()
    return conn


def test_the_view_shows_the_newest_coordinator_read_not_the_stored_field(conn):
    """Proven red 2026-12-04: with the view showing the stored field again (INJECTED, `fields["checked_against_
    source"]`), the line read "2026-10-15, ..." The subagent's later read (2026-12-01) never moves it."""
    data = view.cmd_paper(conn, PAPER)
    assert data["checked_against_source"].startswith("2026-11-29, Claude, partial: every quote checked"), data
    assert data["checked_when_first_read"].startswith("2026-10-15, Claude")


def test_the_export_carries_the_computed_check_beside_the_stored_one(conn):
    """Proven red 2026-12-04, with the live test below: with `newest_coordinator_reads` keeping each paper's OLDEST
    coordinator read (INJECTED, `read_on DESC`), this test read "2026-10-15" and the live test named the papers."""
    conn.row_factory = sqlite3.Row
    paper = next(p for p in export_class(conn, "paper") if p["id"] == PAPER)
    assert paper["checked_against_source"].startswith("2026-10-15")
    assert paper["last_checked_against_source"]["read_on"] == "2026-11-29"
    assert paper["last_checked_against_source"]["computed_from"] == source_checks.COMPUTED_FROM


def test_a_paper_with_no_coordinator_read_says_so():
    assert source_checks.shown(None) == "no check by the coordinator recorded in the paper's reads"


def test_a_read_with_no_detail_shows_no_trailing_colon():
    """PR #199 Copilot review (2026-12-09). Proven red 2026-12-08: with the colon always added (INJECTED, the old
    line), it read "2026-12-08, Claude, full: "."""
    assert source_checks.shown({"read_on": "2026-12-08", "extent": "full", "detail": ""}) == "2026-12-08, Claude, full"
    assert source_checks.shown({"read_on": "2026-12-08", "extent": "partial", "detail": "x"}) == \
        "2026-12-08, Claude, partial: x"


@pytest.mark.live_store
def test_every_paper_shows_its_newest_coordinator_read(live_conn):
    """The card's acceptance: for every paper with a coordinator read, the shown date is its newest one, compared
    with a separate SQL max over the reads."""
    newest = dict(live_conn.execute("SELECT record_id, max(read_on) FROM paper_reads WHERE reader = 'Claude' "
                                    "GROUP BY record_id"))
    computed = source_checks.newest_coordinator_reads(live_conn)
    assert newest, "no coordinator read in the store"
    assert {r: c["read_on"] for r, c in computed.items()} == newest
    example = "qci-applications-portfolio-optimization-on-dirac-3"
    assert source_checks.newest_coordinator_read(live_conn, example)["read_on"] >= "2026-11-29"
