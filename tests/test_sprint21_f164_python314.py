"""F164 (Sprint 21 Task F, q2 = c): this repository runs on a Python 3.14 virtual environment made by uv.

Team lead, 2026-12-12: "we should be using uv with venv for python packages" and "Can we change it to use uv with
venv in this sprint along with the python 3.14 change". Three things decay without a test:

- **Every hook runs under `<repository>/.venv/Scripts/python.exe` and fails closed.** A hook whose interpreter is
  missing exits 127, which Claude Code treats as a non-blocking error: the guard is off and nothing says so, the
  silent-skip class `test_hook_registration.py` exists for. So every command ends `|| exit 2`: a missing
  interpreter, or a hook that crashes, blocks with its error shown instead of passing.
- **The interpreter exists** where the hooks run (Windows; CI on Linux never runs a hook).
- **The current instructions name the venv, never a bare `python`, and never install with pip or `--system`.** The
  scope is the instructions a person or an agent runs today: `CLAUDE.md`, `README.md`, the process documents in
  `docs/`, the skills, the requirements files, and the prompts of Sprint 22 and later. Dated history is never
  rewritten (CHANGELOG, the ADRs, `docs/sprints/`, the past sections of INTAKE_WORKFLOW.md and the master plan,
  past manifests, F140's measured analysis), so it is outside the scope.

Proven red, 2026-12-13: the first test failed against the settings as they stood before the switch (all 14
commands `python "<path>"`); the second failed with its path changed to `.venv/Scripts/pythonX.exe`; the third failed
with `python scripts/run_suite.py` written into SPRINT_CHECKLIST.md, and the fourth with `pip install pytest` written
into requirements-dev.txt. Each was restored and passed. The fail-closed form was fired by bash for 9 hooks (each
blocked its bad input and passed a good one; a missing interpreter exited 2), and live once through the harness.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / ".claude" / "settings.json"
INTERPRETER = "${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe"
HOOK = re.compile(r'^"\$\{CLAUDE_PROJECT_DIR\}/\.venv/Scripts/python\.exe" '
                  r'"\$\{CLAUDE_PROJECT_DIR\}/\.claude/hooks/[a-z_]+\.py" \|\| exit 2$')
# A command that starts the global interpreter: `python` (or python3, python.exe) then a script, -m, or -c.
BARE = re.compile(r"(^|[^A-Za-z0-9_./\\-])python3?(\.exe)? +(-X +utf8 +|-I +|-u +)?"
                  r"(scripts[/\\]|\.claude[/\\]|tests[/\\]|store[/\\]|-m |-c )")
# An install that is not uv into a venv: pip itself, `python -m pip install`, or uv's `--system`.
PIP = re.compile(r"(?<!uv )\bpip3? +install\b|-m +pip +install\b|\buv +pip +install\b[^\n`]*--system")
HISTORY = {"INTAKE_WORKFLOW.md", "ALL_SPRINTS_MASTER_PLAN.md", "F140_TESTING_ANALYSIS.md"}
FIRST_SPRINT_ON_THE_VENV = 22


def hook_commands(settings: dict) -> list[str]:
    return [h["command"] for groups in settings.get("hooks", {}).values() for g in groups
            for h in g.get("hooks", []) if h.get("command")]


def bad_hooks(commands: list[str]) -> list[str]:
    return [c for c in commands if not HOOK.match(c)]


def instruction_files(root: Path) -> list[Path]:
    out = [p for p in (root / "CLAUDE.md", root / "README.md") if p.exists()]
    out += [p for p in sorted((root / "docs").glob("*.md")) if p.name not in HISTORY]
    out += sorted((root / ".claude" / "skills").glob("**/*.md"))
    out += sorted(root.glob("requirements*.txt"))
    for d in sorted((root / "manifests").glob("sprint*")):
        m = re.match(r"sprint(\d+)", d.name)
        if d.is_dir() and m and int(m.group(1)) >= FIRST_SPRINT_ON_THE_VENV:
            out += sorted(d.glob("**/*.md"))
    return out


def offending_lines(text: str, pattern: re.Pattern) -> list[str]:
    return [f"{n}: {line.strip()[:120]}" for n, line in enumerate(text.splitlines(), 1) if pattern.search(line)]


def test_every_hook_runs_under_the_repository_venv_and_fails_closed():
    commands = hook_commands(json.loads(SETTINGS.read_text(encoding="utf-8")))
    assert len(commands) >= 14, f"{len(commands)} hook commands found; the registry holds at least 14"
    bad = bad_hooks(commands)
    assert not bad, ("each hook runs as \"" + INTERPRETER + "\" \"${CLAUDE_PROJECT_DIR}/.claude/hooks/<name>.py\" "
                     f"|| exit 2, so a missing interpreter blocks instead of switching the guard off: {bad}")


@pytest.mark.skipif(sys.platform != "win32", reason="the hooks run only on the Windows desk; CI never runs a hook")
def test_the_hook_interpreter_exists_where_the_hooks_run():
    path = ROOT / ".venv" / "Scripts" / "python.exe"
    assert path.exists(), (f"{path} is missing, so every hook blocks; make it with `uv venv --python 3.14 .venv` and "
                           "fill it from requirements-dev.txt (see that file)")


def test_the_current_instructions_never_start_a_bare_python():
    found = {str(p.relative_to(ROOT)): hits for p in instruction_files(ROOT)
             if (hits := offending_lines(p.read_text(encoding="utf-8"), BARE))}
    assert not found, ("a current instruction starts the global python; name .venv/Scripts/python.exe (the 3.14 venv, "
                       f"F164) instead: {found}")


def test_the_current_instructions_never_install_with_pip_or_system():
    found = {str(p.relative_to(ROOT)): hits for p in instruction_files(ROOT)
             if (hits := offending_lines(p.read_text(encoding="utf-8"), PIP))}
    assert not found, f"install with `uv pip install --python <venv python>`, never pip or --system: {found}"


def test_the_matchers_name_what_they_should_and_pass_what_they_should_not():
    assert bad_hooks(['python "${CLAUDE_PROJECT_DIR}/.claude/hooks/block_x.py"'])
    assert bad_hooks(['"${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe" "${CLAUDE_PROJECT_DIR}/.claude/hooks/x.py"'])
    assert not bad_hooks(['"${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe" '
                          '"${CLAUDE_PROJECT_DIR}/.claude/hooks/block_x.py" || exit 2'])
    assert offending_lines("run `python scripts/run_suite.py`", BARE)
    assert offending_lines("python -X utf8 -c \"print(1)\"", BARE)
    assert not offending_lines("run `.venv/Scripts/python.exe scripts/run_suite.py`", BARE)
    assert not offending_lines("the python 3.14 venv", BARE)
    assert offending_lines("pip install pytest", PIP)
    assert offending_lines("uv pip install --system pytest", PIP)
    assert not offending_lines("uv pip install --python .venv/Scripts/python.exe -r requirements-dev.txt", PIP)
    assert not offending_lines("never pip or --system", PIP)
