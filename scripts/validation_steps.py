#!/usr/bin/env python3
"""Run every Manual Validation step before the hand-over, and fail a step whose output lacks what it promises.

Sprint 19 retrospective i1 (team lead, 2026-11-30): "isn't the rule that you would check them all for errors before
presenting as manual validation?" Step 3 of Sprint 19's hand-over was never run and did not show what it promised;
step 2 was run, but "NOT upgraded Set LOW" went unseen. Each step's command and the exact phrases its "Expect" line
promises are stored in `docs/sprints/SPRINT_N_VALIDATION.json`:

    {"steps": [{"step": 1, "title": "Search the store for a term", "command": ["python", "scripts/<end-user tool>.py", "..."],
                "expect": ["<a phrase the end user sees>", "..."]}]}

A step exercises a function delivered to an end user. A look at a stored row (`scripts/view.py`), a test run (pytest,
`scripts/run_suite.py`) or a dry run (`--dry-run`) is Claude's own check, reported in one line, and this script fails
such a step (Sprint 21 retrospective i2; team lead, 2026-12-14: "These are not 'Manual Validation Steps'. If you ran
them and they worked without error, they are are accepted."). Every step of Sprints 19 to 21 was a `view.py` look.

This script runs each command from the repository root and prints PASS or FAIL per step, with each missing phrase.
Exit 1 when any step fails. A phrase list checks presence, not meaning: the output is still read whole. The
hand-over's steps are written from this file, after it passes (docs/SPRINT_EXECUTION_WORKFLOW.md, Phase 5).

    python scripts/validation_steps.py            # the current sprint's file
    python scripts/validation_steps.py --sprint 19
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def steps_file(sprint: int, root: Path = ROOT) -> Path:
    return root / "docs" / "sprints" / f"SPRINT_{sprint}_VALIDATION.json"


def current_sprint(root: Path = ROOT) -> int:
    return int(json.loads((root / ".claude" / "sprint_status.json").read_text(encoding="utf-8"))
               ["current_sprint"]["number"])


def own_check(command: list[str]) -> str:
    """The reason a command is Claude's own check, not a Manual Validation step; empty when it is not one."""
    words = [c.replace("\\", "/") for c in command]
    if any(w.endswith("scripts/view.py") for w in words):
        return "a look at a stored row (scripts/view.py) is a spot-check"
    if any(w.endswith("scripts/run_suite.py") or w == "pytest" or w.endswith(("/pytest", "/pytest.exe"))
           for w in words):
        return "a test run is Claude's check"
    if "--dry-run" in words:
        return "a dry run is Claude's check"
    return ""


def check(steps: list[dict], root: Path = ROOT) -> list[tuple[dict, list[str], str]]:
    """(step, missing phrases, error) for each step; an empty list and no error is a pass."""
    out = []
    for s in steps:
        if not s.get("command") or not s.get("expect"):
            out.append((s, [], "a step needs a command and at least one expected phrase"))
            continue
        reason = own_check(s["command"])
        if reason:
            out.append((s, [], f"not a Manual Validation step: {reason}; run it, then report it in one line "
                               "(docs/SPRINT_EXECUTION_WORKFLOW.md, \"What Manual Validation is, and is not\")"))
            continue
        cmd = [sys.executable if c == "python" else c for c in s["command"]]
        try:
            proc = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", timeout=300)
        except (OSError, subprocess.TimeoutExpired) as ex:
            out.append((s, list(s["expect"]), f"the command did not run: {type(ex).__name__}: {ex}"))
            continue
        error = f"exit {proc.returncode}: {proc.stderr.strip()[:300]}" if proc.returncode else ""
        out.append((s, [p for p in s["expect"] if p not in proc.stdout], error))
    return out


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    sprint = int(args[args.index("--sprint") + 1]) if "--sprint" in args else current_sprint()
    path = steps_file(sprint)
    if not path.exists():
        print(f"FAIL: {path} does not exist; store each hand-over step there first")
        return 1
    steps = json.loads(path.read_text(encoding="utf-8"))["steps"]
    failed = 0
    for s, missing, error in check(steps):
        ok = not missing and not error
        failed += not ok
        print(f"{'PASS' if ok else 'FAIL'} step {s.get('step')}: {s.get('title', '')}")
        if error:
            print(f"  {error}")
        for p in missing:
            print(f"  missing: {p!r}")
    print(f"{len(steps) - failed} of {len(steps)} steps pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
