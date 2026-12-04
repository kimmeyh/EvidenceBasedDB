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


def test_a_short_item_without_quotes_and_a_wrong_control_are_named(conn):
    result = {"a1": {"class": "quotes too short", "why": "w"},
              "c1": {"class": "quotes hold it", "why": "w"}}
    got = f157.problems(conn, _given({"id": "c1", "value": "v", "quotes": "", "file": ""}), result,
                        {"c1": "value says more than the source"}, {})
    assert any(p.startswith("a1: 'quotes too short' needs source_quotes") for p in got), got
    assert any(p.startswith("control c1") for p in got), got
