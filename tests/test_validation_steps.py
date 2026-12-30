"""Sprint 19 retrospective i1 (team lead, 2026-11-30): every Manual Validation step is run, and its output matched
to what it promises, before the hand-over (scripts/validation_steps.py)."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("validation_steps", ROOT / "scripts" / "validation_steps.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_a_step_whose_output_lacks_a_promised_phrase_fails(tmp_path):
    """Sprint 19's step 3 promised a partial read the viewer did not print. Proven red 2026-11-30: with check()
    returning no missing phrase (INJECTED: `[]` for the comprehension), the second and third steps passed."""
    v = _script()
    steps = [
        {"step": 1, "command": ["python", "-c", "print('Reads (4): partial')"], "expect": ["Reads (4):"]},
        {"step": 2, "command": ["python", "-c", "print('Yields (31)')"], "expect": ["Reads (4):"]},
        {"step": 3, "command": ["python", "-c", "print('NOT upgraded Set LOW')"], "expect": ["NOT upgraded. Set LOW"]},
    ]
    results = v.check(steps, tmp_path)
    assert [(missing, error) for _, missing, error in results] == [
        ([], ""), (["Reads (4):"], ""), (["NOT upgraded. Set LOW"], "")]


def test_a_failing_command_or_an_empty_step_fails(tmp_path):
    v = _script()
    results = v.check([{"step": 1, "command": ["python", "-c", "import sys; print('ok'); sys.exit(3)"],
                        "expect": ["ok"]},
                       {"step": 2, "command": ["python", "-c", "print(1)"], "expect": []}], tmp_path)
    assert results[0][2].startswith("exit 3")
    assert "needs a command" in results[1][2]


def test_a_spot_check_a_test_run_or_a_dry_run_is_refused(tmp_path):
    """Sprint 21 retrospective i2: the team lead rejected 10 view.py looks as Manual Validation steps (2026-12-14).
    Proven red 2026-12-26: with check() not calling own_check (INJECTED), the four steps ran instead."""
    v = _script()
    steps = [
        {"step": 1, "command": ["python", "scripts/view.py", "assertion", "x"], "expect": ["x"]},
        {"step": 2, "command": ["python", "-m", "pytest", "tests/test_x.py"], "expect": ["passed"]},
        {"step": 3, "command": ["python", "scripts\\run_suite.py", "--changed"], "expect": ["PASSED"]},
        {"step": 4, "command": ["python", "scripts/f117_review.py", "finalize", "--dry-run"], "expect": ["x"]},
        {"step": 5, "command": ["python", "-c", "print('an end-user result')"], "expect": ["an end-user result"]},
    ]
    errors = [error for _, _, error in v.check(steps, tmp_path)]
    assert all(e.startswith("not a Manual Validation step") for e in errors[:4]), errors
    assert errors[4] == ""


def test_main_exits_1_on_a_failed_step_and_on_a_missing_file(tmp_path, monkeypatch, capsys):
    v = _script()
    monkeypatch.setattr(v, "ROOT", tmp_path)
    monkeypatch.setattr(v, "steps_file", lambda sprint, root=tmp_path: tmp_path / f"S{sprint}.json")
    assert v.main(["--sprint", "7"]) == 1 and "does not exist" in capsys.readouterr().out
    (tmp_path / "S7.json").write_text(json.dumps({"steps": [
        {"step": 1, "command": ["python", "-c", "print('a')"], "expect": ["b"]}]}), encoding="utf-8")
    monkeypatch.setattr(v, "check", lambda steps: [(steps[0], ["b"], "")])
    assert v.main(["--sprint", "7"]) == 1 and "FAIL step 1" in capsys.readouterr().out
