"""Sprint 21 Task D (F157 batch 2): the batch runs batch 1's code with its own folder and seed, and batch 1 is left
as it was.

Proven red 2026-12-12 by injection: with batch 2 taking the Sprint 20 module by a plain import, so that it changed
that module's globals, the first test failed (batch 1's SEED read batch 2's); with `state_ids` reading only "items",
the second failed (the control id "c" was missing).
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_batch_2_leaves_batch_1s_seed_folder_and_skip_set_as_they_were(monkeypatch):
    s20 = _load("sprint20_f157_requotes", "sprint20_f157_requotes.py")
    monkeypatch.setitem(sys.modules, "sprint20_f157_requotes", s20)  # what a plain import would find
    before = (s20.SEED, s20.WORK, s20.f153_ids)
    b2 = _load("test_b2", "sprint21_f157_batch2.py")
    assert (s20.SEED, s20.WORK, s20.f153_ids) == before
    assert s20.SEED == "F157-sprint20-2026-12-04"
    assert b2.s20 is not s20 and b2.s20.SEED == b2.SEED != s20.SEED and b2.s20.WORK == b2.WORK != s20.WORK


def test_an_agreed_control_takes_the_readers_class_and_no_other_control_changes(monkeypatch):
    """Proven red 2026-12-12: with `_run_files_agreed` returning the controls unchanged (INJECTED), the agreed
    control kept its "quotes hold it" key."""
    b2 = _load("test_b2_agreed", "sprint21_f157_batch2.py")
    monkeypatch.setattr(b2, "_RUN_FILES", lambda run: ({}, {"rbf-baseline-setup": "quotes hold it",
                                                            "other": "quotes hold it"}, {}))
    _, controls, _ = b2._run_files_agreed("r004")
    assert controls == {"rbf-baseline-setup": "quotes too short", "other": "quotes hold it"}
    assert b2.s20._run_files is b2._run_files_agreed


def test_the_skip_set_holds_every_item_and_control_of_a_state_file(tmp_path):
    b2 = _load("test_b2_ids", "sprint21_f157_batch2.py")
    state = tmp_path / "state.json"
    state.write_text(json.dumps({"runs": {"001": {"items": ["a", "b"], "controls": {"c": "held"}},
                                          "002": {"items": ["d"], "controls": {}}}}), encoding="utf-8")
    assert b2.state_ids(state) == {"a", "b", "c", "d"}
    assert b2.state_ids(tmp_path / "missing.json") == set()
    (tmp_path / "in").mkdir()
    (tmp_path / "in" / "s001.json").write_text(json.dumps({"items": [{"id": "e"}]}), encoding="utf-8")
    assert b2.run_input_ids(tmp_path / "in") == {"e"}


def test_the_f151_quote_fix_replaces_once_and_refuses_a_context_it_was_not_written_for():
    """Proven red 2026-12-13: with `fixed_quotes` returning the context unchanged when the old quote is absent
    (INJECTED `return context` in place of the raise), the last assertion failed."""
    import pytest
    b2 = _load("test_b2_fix", "sprint21_f157_batch2.py")
    aid = "f151-hgb-default-l2-zero-unstable-at-extreme-imbalance"
    old, new = b2.QUOTE_FIX[aid]
    once = b2.fixed_quotes(aid, f'"x" (a); {old}')
    assert once == f'"x" (a); {new}' and b2.fixed_quotes(aid, once) == once
    assert b2.fixed_quotes("other", "anything") == "anything"
    with pytest.raises(ValueError, match="not in the stored quotes"):
        b2.fixed_quotes(aid, '"x" (a)')


def test_the_recheck_total_refuses_a_run_with_no_result_or_a_problem(tmp_path, monkeypatch, capsys):
    """Proven red 2026-12-13: with `recheck_report` skipping a run that has no result instead of refusing
    (INJECTED `continue` without the append), the total printed 1 item and the first assertion failed."""
    import pytest
    b2 = _load("test_b2_report", "sprint21_f157_batch2.py")
    monkeypatch.setattr(b2, "WORK", tmp_path)
    monkeypatch.setattr(b2, "recheck_problems", lambda given, result: ["bad"] if "x" in result else [])
    (tmp_path / "recheck" / "in").mkdir(parents=True)
    (tmp_path / "recheck" / "out").mkdir()
    for run, ids in (("c001", ["a"]), ("c002", ["b"])):
        (tmp_path / "recheck" / "in" / f"{run}.json").write_text(json.dumps({"items": [{"id": i} for i in ids]}),
                                                                 encoding="utf-8")
    (tmp_path / "recheck" / "out" / "c001.json").write_text(json.dumps({"a": {"verdict": "held"}}), encoding="utf-8")
    with pytest.raises(SystemExit, match="c002: no result"):
        b2.recheck_report()
    (tmp_path / "recheck" / "out" / "c002.json").write_text(json.dumps({"x": {"verdict": "held"}}), encoding="utf-8")
    with pytest.raises(SystemExit, match="c002: has problems"):
        b2.recheck_report()
    (tmp_path / "recheck" / "out" / "c002.json").write_text(json.dumps({"b": {"verdict": "held in part"}}),
                                                            encoding="utf-8")
    assert b2.recheck_report() == 0
    assert "2 requoted items: {'held': 1, 'held in part': 1}" in capsys.readouterr().out
