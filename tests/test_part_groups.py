"""Sprint 19 (INTAKE_WORKFLOW.md section 82): a part group (one paper of a multi-paper ledger group, brief `<g>-rN`)
is told from a re-entry by the committed rankings, and both the review builder and the applier take its records from
`scripts/part_groups.py`. Also `full_read_apply.decided_later` for a row a later script changed."""
from __future__ import annotations

import importlib.util
import json
import sqlite3
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


parts_mod = _load("part_groups")
apply = _load("full_read_apply")


def _files(tmp_path, selected, groups=None):
    ledger = tmp_path / "ledger.json"
    ledger.write_text(json.dumps({"groups": groups or {"g1": {"records": [{"record_id": "a"}, {"record_id": "b"},
                                                                             {"record_id": "c"}]}}}), encoding="utf-8")
    ranking = tmp_path / "ranking.json"
    ranking.write_text(json.dumps({"selected": selected}), encoding="utf-8")
    return (ranking,), ledger


def test_a_part_names_its_group_and_record_and_a_whole_group_is_no_part(tmp_path):
    rankings, ledger = _files(tmp_path, [{"record_id": "a", "group": "g1", "brief": "g1-r1"},
                                         {"record_id": "b", "group": "g1", "brief": "g1-r2"},
                                         {"record_id": "x", "group": "g9", "brief": "g9"}])
    got = parts_mod.parts(rankings, ledger)
    assert got == {"g1-r1": ("g1", ["a"]), "g1-r2": ("g1", ["b"])}
    assert parts_mod.parts_of("g1", got) == {"a", "b"}


def test_a_second_read_is_a_part_and_takes_nothing_out_of_the_group_read_first(tmp_path):
    """Sprint 20 Task A (INTAKE_WORKFLOW.md section 86): g848 was read and applied whole in Sprint 19; its page is read
    again as g848-r1. If parts_of took the record out of g848, a re-apply of g848 would refuse its own reader file.
    Proven red 2026-12-04: with `parts_of` no longer skipping second reads (INJECTED), it returned {"p"} for g848."""
    rankings, ledger = _files(tmp_path, [{"record_id": "p", "group": "g848", "brief": "g848-r1",
                                          "second_read_of": "g848"}],
                              groups={"g848": {"records": [{"record_id": "p"}]}})
    table = parts_mod.parts(rankings, ledger)
    assert table == {"g848-r1": ("g848", ["p"])}
    second = parts_mod.second_reads(rankings)
    assert second == {"g848-r1"}
    assert parts_mod.parts_of("g848", table, second) == set()


def test_every_selection_since_sprint_19_is_a_ranking_part_groups_reads():
    """Sprint 21 Task B: the Sprint 21 selection was not in RANKINGS, so its g157-r1 (one paper of g157) was taken
    for a re-entry of g157 and finalize refused every re-entry-named group. Proven red 2026-12-12: with the Sprint 21
    selection left out of RANKINGS (as it was), this test named it."""
    names = {p.name for p in parts_mod.RANKINGS}
    want = {"sprint19_reading_ranking.json"} | {p.name for p in (ROOT / "manifests").glob("sprint2*_reading_selection.json")}
    assert want - names == set()


def test_the_sprint_20_selection_marks_each_second_read():
    """The committed selection: each brief that reads a group already read under its own name is marked, and every
    QCi page Sprint 19 read in part is one of them."""
    sel = json.loads((ROOT / "manifests" / "sprint20_reading_selection.json").read_text(encoding="utf-8"))["selected"]
    marked = {x["brief"]: x["second_read_of"] for x in sel if x.get("second_read_of")}
    assert marked == {"g848-r1": "g848", "g851-r1": "g851", "g854-r1": "g854", "g860-r1": "g860"}
    assert len(sel) == 61 and sel[-1]["record_id"] == "mancilla-2026-bar-quantum-credit-models-substack"


def test_a_part_whose_record_is_not_its_groups_is_refused(tmp_path):
    """Proven red 2026-11-28: with the ledger-membership check removed (INJECTED), parts() returned the stray part."""
    rankings, ledger = _files(tmp_path, [{"record_id": "z", "group": "g1", "brief": "g1-r1"}])
    with pytest.raises(ValueError, match="not a record of ledger group g1"):
        parts_mod.parts(rankings, ledger)


def test_two_parts_that_read_one_record_are_refused(tmp_path):
    """Proven red 2026-11-28: with the shared-record check removed (INJECTED), both parts were returned."""
    rankings, ledger = _files(tmp_path, [{"record_id": "a", "group": "g1", "brief": "g1-r1"},
                                         {"record_id": "a", "group": "g1", "brief": "g1-r2"}])
    with pytest.raises(ValueError, match="already read by part g1-r1"):
        parts_mod.parts(rankings, ledger)


@pytest.fixture
def ledger_g1(monkeypatch):
    monkeypatch.setattr(apply, "ledger", lambda: {"groups": {"g1": {"records": [
        {"record_id": "a"}, {"record_id": "b"}, {"record_id": "c"}]}}})
    monkeypatch.setattr(apply.part_groups, "parts", lambda *a, **k: {"g1-r1": ("g1", ["a"])})
    monkeypatch.setattr(apply, "REVIEWED_ON", {})
    monkeypatch.setattr(apply, "UNREAD", {})


def test_the_applier_takes_a_parts_record_from_the_part_map(ledger_g1):
    """Proven red 2026-11-28: with group_records reading the part map no more (INJECTED), g1-r1 raised "re-enters
    what g1 left unread, and g1 has no review", the error that stopped 22 Sprint 19 groups."""
    assert apply.group_records("g1-r1") == {"a"}


def test_a_whole_group_leaves_out_what_its_parts_read(ledger_g1):
    """Proven red 2026-11-28: with the whole group's records taken without parts_of (INJECTED), "a" was entered by
    the group as well as by its part."""
    assert apply.group_records("g1") == {"b", "c"}


def test_a_real_re_entry_still_needs_its_predecessors_review(ledger_g1, monkeypatch):
    """With no part named g1-r1, it is a re-entry of g1 (F125), and g1 has no review."""
    monkeypatch.setattr(apply.part_groups, "parts", lambda *a, **k: {})
    with pytest.raises(ValueError, match="re-enters what g1 left unread, and g1 has no review"):
        apply.group_records("g1-r1")


def _row(reason: str):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE records (id TEXT, updated_reason TEXT)")
    conn.execute("INSERT INTO records VALUES ('x', ?)", (reason,))
    return conn


def test_a_full_read_row_a_later_script_changed_is_not_checked_again():
    """Proven red 2026-11-28: with decided_later reading only Manual Validation notes again (INJECTED), this row
    counted as not decided, and F136's re-apply test saw Task E's 18 rows checked."""
    reason = (f"2026-11-21 (Sprint 18 Task D, F114): {apply.FULL_READ_MARK} | 2026-11-28 (Sprint 19 Task E, F152): "
              "quotes added that hold the value; scripts/sprint19_f152_requotes.py (fields: citation_context)")
    a = SimpleNamespace(id="x", updated="2026-11-21")
    assert apply.decided_later(_row(reason), a)
    assert not apply.decided_later(_row(reason), SimpleNamespace(id="x", updated="2026-11-28"))  # same day: written
