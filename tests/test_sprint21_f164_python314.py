"""F164 (Sprint 21 Task F, q2 = c): this repository runs on a Python 3.14 virtual environment made by uv.

Team lead, 2026-12-12: "we should be using uv with venv for python packages" and "Can we change it to use uv with
venv in this sprint along with the python 3.14 change". Three things decay without a test:

- **Every hook runs under `<repository>/.venv/Scripts/python.exe`, and falls back to the global `python` only when
  that interpreter is missing.** A missing interpreter exits 127, which Claude Code treats as a non-blocking error:
  the guard would be off and nothing would say so, the silent-skip class `test_hook_registration.py` exists for. So
  each command runs the same hook under the global `python` on 127 (a fresh clone, a venv being rebuilt, Linux or
  macOS), and passes every other exit code through unchanged. Only 127 falls back: a hook that ran has read its
  input, so running it again would read nothing and allow. A first version ended each command `|| exit 2`; the
  fresh-eyes review of 949f701 found that a missing venv then blocked every tool, the repair included, and that a
  crashing Stop hook would loop.
- **The interpreter runs and is 3.14** where the hooks run (Windows; CI on Linux never runs a hook).
- **The current instructions name the venv, never a bare `python`, and never install with pip or `--system`.** The
  scope is the instructions a person or an agent runs today: `CLAUDE.md`, `README.md`, the process documents in
  `docs/`, the skills, the requirements files, and the prompts of Sprint 22 and later. Dated history is never
  rewritten (CHANGELOG, the ADRs, `docs/sprints/`, the past sections of INTAKE_WORKFLOW.md and the master plan,
  past manifests, F140's measured analysis), so it is outside the scope.

Proven red, 2026-12-13: the first test failed against the settings before the switch (all 14 commands
`python "<path>"`) and against the `|| exit 2` form; the second failed with its path changed to
`.venv/Scripts/pythonX.exe`, and with its expected version changed to (3, 99); the third failed with `python scripts/run_suite.py` written into SPRINT_CHECKLIST.md,
and the fourth with `pip install pytest` written into requirements-dev.txt. Each was restored and passed. The form
was fired by bash for the 9 hooks a single input can test, under the venv and with the venv path missing: each
blocked its bad input and allowed a good one both ways; the 4 stateful hooks run under 3.14 in their own tests.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / ".claude" / "settings.json"
FORM = ('"${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe" "${CLAUDE_PROJECT_DIR}/.claude/hooks/<name>.py"; r=$?; '
        'if [ $r -eq 127 ]; then python "${CLAUDE_PROJECT_DIR}/.claude/hooks/<name>.py"; else exit $r; fi')
HOOK = re.compile(r'^"\$\{CLAUDE_PROJECT_DIR\}/\.venv/Scripts/python\.exe" '
                  r'"\$\{CLAUDE_PROJECT_DIR\}/\.claude/hooks/(?P<name>[a-z_]+)\.py"; r=\$\?; '
                  r'if \[ \$r -eq 127 \]; then python "\$\{CLAUDE_PROJECT_DIR\}/\.claude/hooks/(?P=name)\.py"; '
                  r'else exit \$r; fi$')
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


def test_every_hook_runs_under_the_repository_venv_and_falls_back_only_when_it_is_missing():
    commands = hook_commands(json.loads(SETTINGS.read_text(encoding="utf-8")))
    assert len(commands) >= 14, f"{len(commands)} hook commands found; the registry holds at least 14"
    bad = bad_hooks(commands)
    assert not bad, f"each hook command is {FORM} (the hook's own name twice): {bad}"


@pytest.mark.skipif(sys.platform != "win32", reason="the hooks run only on the Windows desk; CI never runs a hook")
def test_the_hook_interpreter_runs_and_is_python_314_where_the_hooks_run():
    path = ROOT / ".venv" / "Scripts" / "python.exe"
    assert path.exists(), (f"{path} is missing, so every hook falls back to the global python; make it with "
                           "`uv venv --python 3.14 .venv` and fill it from requirements-dev.txt (see that file)")
    out = subprocess.run([str(path), "-c", "import sys; print(sys.version_info[:2])"], capture_output=True,
                         text=True, timeout=60)
    assert out.returncode == 0 and out.stdout.strip() == "(3, 14)", (
        f"{path} does not run as Python 3.14 (its base interpreter may be gone): {out.stdout!r} {out.stderr!r}")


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
    good = FORM.replace("<name>", "block_x")
    assert not bad_hooks([good])
    assert bad_hooks(['python "${CLAUDE_PROJECT_DIR}/.claude/hooks/block_x.py"'])
    assert bad_hooks(['"${CLAUDE_PROJECT_DIR}/.venv/Scripts/python.exe" "${CLAUDE_PROJECT_DIR}/.claude/hooks/x.py" '
                      '|| exit 2'])
    assert bad_hooks([good.replace("-eq 127", "-ne 0")])  # falling back on any failure would run a hook twice
    assert bad_hooks([FORM.replace("<name>", "block_x", 1).replace("<name>", "block_y")])  # a different hook
    assert offending_lines("run `python scripts/run_suite.py`", BARE)
    assert offending_lines("python -X utf8 -c \"print(1)\"", BARE)
    assert not offending_lines("run `.venv/Scripts/python.exe scripts/run_suite.py`", BARE)
    assert not offending_lines("the python 3.14 venv", BARE)
    assert offending_lines("pip install pytest", PIP)
    assert offending_lines("uv pip install --system pytest", PIP)
    assert not offending_lines("uv pip install --python .venv/Scripts/python.exe -r requirements-dev.txt", PIP)
    assert not offending_lines("never pip or --system", PIP)
