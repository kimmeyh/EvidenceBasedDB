"""Sprint 20 Task D (F157, INTAKE_WORKFLOW.md section 87): `scripts/sprint20_f157_requotes.py check` adds a
subagent's "quotes too short" passages to the stored quotes and checks the whole against the paper with
`require_verbatim`, value included, before anything is written; and a wrong answer on a hidden control is named."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from store import create_store  # noqa: E402
from store.ingest import AssertionRecord, insert_verified_assertion  # noqa: E402
from store.quotes import plain, require_verbatim  # noqa: E402

_spec = importlib.util.spec_from_file_location("f157", ROOT / "scripts" / "sprint20_f157_requotes.py")
f157 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f157)

SOURCE = plain("We show that the problem is intractable for R above two. The budget is fixed at 40 hours.")
STORED = '"the problem is intractable for R" (p.3)'
VALUE = "The problem is intractable for R above two, with a budget fixed at 40 hours"


@pytest.fixture
def conn(tmp_path, monkeypatch):
    c = create_store(tmp_path / "evidence.db")
    a = AssertionRecord(id="a1", value="the problem is intractable for R", provenance="p1, p.3", evidence_tag="N/A",
                        context="qml", citation_context=STORED, derivation="extracted", certainty="high",
                        certainty_reasons="test", fidelity="exact", reading_level=10, updated="2026-11-20",
                        updated_reason="test")
    insert_verified_assertion(c, a, require_verbatim(a.id, a.citation_context, SOURCE, value=a.value))
    c.execute("UPDATE records SET value = ? WHERE id = 'a1'", (VALUE,))
    c.commit()
    monkeypatch.setattr(f157, "source_text", lambda f: SOURCE)
    yield c
    c.close()


def _given(*extra):
    return {"items": [{"id": "a1", "value": VALUE, "quotes": STORED, "file": "paper.pdf"}, *extra]}


def test_quotes_that_hold_the_value_pass(conn):
    result = {"a1": {"class": "quotes too short", "why": "the budget sentence", "anchor": "p.3",
                     "source_quotes": ["intractable for R above two", "The budget is fixed at 40 hours"]}}
    assert f157.problems(conn, _given(), result, {}, {}) == []


def test_a_quote_not_in_the_paper_or_a_number_no_quote_holds_is_named(conn):
    """Proven red 2026-12-04: with `problems` no longer calling `requoted` (INJECTED, the try block replaced by
    `pass`), both bad results passed with no problem."""
    invented = {"a1": {"class": "quotes too short", "why": "w", "anchor": "p.3",
                       "source_quotes": ["intractable for R above two", "The budget is fixed at 50 hours"]}}
    assert any("a1" in p for p in f157.problems(conn, _given(), invented, {}, {}))
    no_number = {"a1": {"class": "quotes too short", "why": "w", "anchor": "p.3",
                        "source_quotes": ["intractable for R above two", "The budget is fixed"]}}
    assert any("a1" in p for p in f157.problems(conn, _given(), no_number, {}, {}))


def test_a_control_shows_the_reader_nothing_taken_from_another_item():
    """r001 to r005 showed each "held" control the audit why of another item, and every reader named the mismatch,
    so the controls could be told apart. Proven red 2026-12-04: with `reader_item` passing every field through
    (INJECTED, `{**x, "file": file}`), the borrowed why reached the reader."""
    pool = {"a001": [{"id": f"x{i}", "value": f"v{i}", "quotes": f'"q{i}" (p.1)', "provenance": f"paper{i}, p.1",
                      "audit_why": f"why of x{i}", "audit_run": "a001"} for i in range(6)]}
    held = [{"id": f"h{i}", "value": f"hv{i}", "quotes": f'"hq{i}" (p.2)', "provenance": f"hp{i}, p.2"}
            for i in range(2)]
    ctl = f157.t.source_controls(pool, held, set(), "r900")
    for c, _ in ctl.values():
        shown = f157.reader_item(c, "paper.pdf")
        assert set(shown) == {"id", "value", "quotes", "provenance", "file"}, shown


def test_the_readers_check_treats_a_control_like_any_item():
    """`verify`, the reader's check, gives the same kind of answer for a control and an item: it never names a
    control. Before, readers ran `check`, which printed "control X: answered ..."; the r010 reader changed a
    control's class after reading it. Proven red 2026-12-04: with `reader_problems` passing the run's controls to
    `source_problems` (INJECTED), the control line appeared."""
    given = {"items": [{"id": "c1", "value": VALUE, "quotes": STORED, "file": "paper.pdf"}]}
    result = {"c1": {"class": "quotes too short", "why": "w", "anchor": "p.3",
                     "source_quotes": ["intractable for R above two", "The budget is fixed at 40 hours"]}}
    assert f157.reader_problems(given, result, {}, source=lambda f: SOURCE) == []
    wrong = {"c1": {"class": "quotes too short", "why": "w", "anchor": "p.3", "source_quotes": ["not in the paper"]}}
    got = f157.reader_problems(given, wrong, {}, source=lambda f: SOURCE)
    assert got and not any("control" in p for p in got), got


def test_a_short_item_without_quotes_and_a_wrong_control_are_named(conn):
    result = {"a1": {"class": "quotes too short", "why": "w"},
              "c1": {"class": "quotes hold it", "why": "w"}}
    got = f157.problems(conn, _given({"id": "c1", "value": "v", "quotes": "", "file": ""}), result,
                        {"c1": "value says more than the source"}, {})
    assert any(p.startswith("a1: 'quotes too short' needs source_quotes") for p in got), got
    assert any(p.startswith("control c1") for p in got), got


def test_a_decided_cut_writes_the_narrower_value_and_its_basis_and_refuses_a_value_that_moved(conn):
    """The team lead's q7, q8 and q14 = a (2026-12-08): a "value says more" item takes its cut value, with its cut
    basis added as quotes, checked by require_verbatim against the cut value; a cut whose basis does not hold its
    number, a value changed since the reader saw it, and a result neither requoted nor cut are refused. Proven red
    2026-12-08: with the cut's value left as stored (INJECTED, `a.value = ...` removed), the written value was the
    stored one and the first assertion failed."""
    item = {"id": "a1", "value": VALUE, "file": "paper.pdf"}
    cut = {"class": f157.MORE, "why": "w", "cut_value": "The budget is fixed at 40 hours",
           "cut_basis": ["The budget is fixed at 40 hours"]}
    a, _, fields = f157.decided_one(conn, item, cut, {})
    assert a.value == "The budget is fixed at 40 hours" and fields == {"value", "citation_context"}
    assert a.citation_context.endswith('"The budget is fixed at 40 hours" (p.3)')
    with pytest.raises(ValueError):
        f157.decided_one(conn, item, {**cut, "cut_value": "The budget is fixed at 50 hours"}, {})
    with pytest.raises(ValueError, match="changed in the store"):
        f157.decided_one(conn, {**item, "value": "older"}, cut, {})
    with pytest.raises(ValueError, match="neither requoted nor cut"):
        f157.decided_one(conn, item, {"class": "quotes hold it", "why": "w"}, {})
    # a re-run finds the cut already written and takes it (the 2026-12-08 trial's second apply refused it)
    conn.execute("UPDATE records SET value = ? WHERE id = 'a1'", (cut["cut_value"],))
    assert f157.decided_one(conn, item, cut, {})[0].value == cut["cut_value"]
