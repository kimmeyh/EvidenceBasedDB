"""Stop hook enforcing the sprint auto-advance window (Sprint 4 Task I, F15).

SPRINT_EXECUTION_WORKFLOW.md, Invariant 1: between Phase 3.7 approval and
the start of Phase 5's team-lead validation, do NOT ask permission at task
or phase boundaries; state the next action in one sentence and execute.
Before approval, asking is REQUIRED. From validation onward, asking is
CORRECT.

That rule lived only in prose, and this repository has already paid for a
prose-only rule of exactly this shape: the AskUserQuestion ban was violated
twice in one Sprint 2 session before `block_ask_user_question.py` made it
mechanical. Modeled on spamfilter-multi's `sprint-auto-advance.ps1`
(read-only source, 2026-09-18 survey), rewritten in Python for this
repository's own hook convention and with its own fixture set
(tests/test_block_procedural_question_stop.py).

Blocks a stop only when ALL of these hold:
  1. the branch matches ^feature/<digits>_Sprint_<N>;
  2. .claude/sprint_status.json has plan_approved true AND a Phase 4 status
     ("Phase 4.1 Execution -- ..." or the older "phase_4_execution")
     (the window: approved, executing, not yet at Phase 5);
  3. the plan document named by plan_doc exists;
  4. the last assistant message ends in a procedural question ("shall I",
     "want me to", "should I proceed", a bare "next:", a final paragraph
     ending in "?") AND does not cite a named SPRINT_STOPPING_CRITERIA.md
     criterion ("Criterion N", the "STOP:" template, "Class 1|2|3
     decision", "BLOCKED", "Manual Validation").

Separately, on every branch and in every phase (Sprint 9 retrospective I1):
a last line shaped like the status footer ("MM/DD/YYYY h:mmam | ...") is
blocked when its time is more than 5 minutes from the clock. Payload key
now_override sets the clock for tests.

And on a sprint branch in Phases 5 to 7 (Sprint 9 retrospective I7): a stop
is blocked while any check on the PR named in sprint_status.json is failing
or still running (`gh pr checks`). Checks that cannot be read allow the stop,
and so does a message citing a stopping criterion, a "STOP:" line or BLOCKED.
Payload key ci_checks_override supplies the checks for tests.

And on a sprint branch from Sprint 19 on, in every phase (F151, Sprint 19
Task A; team lead 2026-11-22: "store all quesitons, decisions and Improvement
in full ... always re-ask with the full contents every time"): when the last
message asks an item (a "q1." or "i1." title and a "(Recommendation)"), every
item it asks must be stored in `docs/sprints/SPRINT_N_DECISIONS.md`, every
open entry of that file must be in the message, and each one's text must be
the stored text pasted unchanged (compared with `*`, `#` and runs of
whitespace ignored, so a heading may be shown in bold). The window and a
cited criterion do not change this check. A message that names an open
entry anywhere and asks for an answer ("Answer with", "your answer",
"waits on your", "all as recommended") is an ask too (F158, team lead
2026-11-29: "always re-ask the full questions ... before asking for their
answers").

And on a sprint branch from Sprint 19 on, in every phase (Sprint 19
retrospective i2): a message whose last paragraph asks the team lead a
choice in prose ("tell me how to continue", "shall I", a final "?") and
carries no titled q or i item is blocked. A final status-footer paragraph
is skipped when the last paragraph is found, here and in the window check.

And on a sprint branch, before `plan_approved` is true, a message that asks
for plan approval must show every task title of the plan's Tasks table
(F158: "always present the sprint plan for approval").

Outside the window the auto-advance check is silent: pre-approval and Phase
5+ questions are correct, and a message that cites a criterion is a
legitimate stop.

Exit 0 = allow stop. Exit 2 = block with guidance on stderr.
Bypass: branch name containing allow_stop_hook_bypass (same token as
verify_closeout_complete.py). Payload keys repo_override and branch_override
let tests run the hook against a scratch repository.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BRANCH_PATTERN = re.compile(r"^feature/\d+_Sprint_(\d+)")

# The window: plan approved and a Phase 4 status. Phase 5 (validation) and
# later are outside it, as is anything before approval. The phase number is
# read from either status form: "Phase 4.1 Execution -- ..." (the footer's
# format, one format since Sprint 7 retrospective I6) or the older
# "phase_4_execution". A "phase_4" prefix check read "Phase 4.1" as outside
# the window, which would have silenced this hook without a sign.
WINDOW_PHASE = 4
PHASE_NUMBER = re.compile(r"(?i)^\s*phase[ _](\d+)(?=[._ ]|$)")


def phase_number(status: str) -> int | None:
    m = PHASE_NUMBER.match(status)
    return int(m.group(1)) if m else None

# A message that names a stopping criterion (or one of the workflow's other
# sanctioned stop shapes) is allowed to stop even if it asks a question.
CRITERION_PATTERNS = [
    re.compile(r"(?i)\b(stopping\s+)?criterion\s+\d+\b"),
    re.compile(r"(?m)^\s*STOP:"),
    re.compile(r"(?i)\bclass[ -]?[123]\b"),
    re.compile(r"\bBLOCKED\b"),
    re.compile(r"(?i)\bblocked\s+precondition\b"),
    re.compile(r"(?i)\bmanual\s+validation\b"),
]

# Procedural-question shapes, scanned over the tail of the message.
QUESTION_PATTERNS = [
    re.compile(r"(?i)\bwant\s+me\s+to\b"),
    re.compile(r"(?i)\bshall\s+i\b"),
    re.compile(r"(?i)\bshould\s+i\s+(proceed|continue|go\s+ahead|start|move)\b"),
    re.compile(r"(?i)\blet\s+me\s+know\s+(if|when|whether|which|how)\b"),
    re.compile(r"(?i)\bready\s+to\s+proceed\b"),
    re.compile(r"(?i)\bwould\s+you\s+like\b"),
    re.compile(r"(?i)\bdo\s+you\s+want\b"),
    re.compile(r"(?im)^\s*next:\s*$"),
]

# An option line: "1. Yes", or the 2026-11-07 shape's lettered "- a. (Recommendation) Yes" (review of the format
# change: the old pattern took only digit lines, so a lettered list hid the question above it).
NUMBERED_LINE = re.compile(r"^\s*(?:-\s*)?(?:\d+|[a-z])[.)]\s+")
# The shape's item title, "q1. Proceed to Task C?" (or i1.), with its options in the same paragraph.
ITEM_QUESTION = re.compile(r"(?im)^\s*[qi]\d+\.\s.*\?\s*$")

# Sprint 9 retrospective I1: the status footer. Two footers in Sprint 9
# (about 3:48 and 3:58) were typed by hand and wrong; the script said 3:37.
# The rule and the script both existed; the failure was not running it. So
# any footer-shaped last line is checked against the clock, on every branch
# and in every phase (the footer rule is global). A message with no footer
# passes: this checks the footer's truth, not its presence.
FOOTER = re.compile(r"^(\d{2})/(\d{2})/(\d{4}) (\d{1,2}):(\d{2})(am|pm) \| ")
FOOTER_TOLERANCE_MINUTES = 5


def footer_error(message: str, now: datetime) -> str | None:
    """A reason when the message's last line is a footer whose time is more
    than FOOTER_TOLERANCE_MINUTES from `now`; None otherwise."""
    lines = [ln.strip().strip("`").strip() for ln in message.splitlines() if ln.strip()]
    if not lines:
        return None
    m = FOOTER.match(lines[-1])
    if not m:
        return None
    month, day, year, hour, minute, half = m.groups()
    hour_24 = int(hour) % 12 + (12 if half == "pm" else 0)
    try:
        stamped = datetime(int(year), int(month), int(day), hour_24, int(minute))
    except ValueError:
        return f"the footer {lines[-1]!r} is not a real date and time"
    off = abs((now - stamped).total_seconds()) / 60
    if off <= FOOTER_TOLERANCE_MINUTES:
        return None
    return (f"the footer says {stamped:%m/%d/%Y %I:%M%p}, the clock says "
            f"{now:%m/%d/%Y %I:%M%p} ({off:.0f} minutes apart)")


# Sprint 9 retrospective I7 (team lead, 2026-10-18, Q1 = 2): CI on PR #88 was
# red for three days, through the Manual Validation hand-over, and no step
# read it. From Phase 5 (hand-over) to Phase 7 (gh pr ready), a stop is
# blocked while any check on the sprint's PR is failing or still running.
CI_PHASES = (5, 6, 7)
CI_NOT_GREEN = ("fail", "pending", "cancel")

# A failure Claude cannot fix (an Actions outage, a cancelled run, a fix that
# needs the team lead) must still be reportable (PR #88 review, 2026-10-18:
# without this the only way out was renaming the branch). A stop that cites a
# stopping criterion by number, a "STOP:" line or BLOCKED is allowed. The
# wider CRITERION_PATTERNS are not used: "Manual Validation" would excuse
# every hand-over, which is the case this check exists for.
CI_ESCAPE_PATTERNS = CRITERION_PATTERNS[:4]


def ci_error(checks: list[dict]) -> str | None:
    """A reason when any check is not green; None otherwise."""
    bad = [f"{c.get('name', '?')} ({c.get('bucket')})" for c in checks if c.get("bucket") in CI_NOT_GREEN]
    return ", ".join(bad) if bad else None


def _pr_checks(payload: dict, pr: int, cwd: str) -> list[dict] | None:
    """The PR's checks, or None when they cannot be read. Payload key
    ci_checks_override supplies them for tests. A failure to read them (gh
    missing, offline, no checks yet) ALLOWS the stop: this control must not
    trap a session that cannot reach GitHub."""
    if "ci_checks_override" in payload:
        return payload["ci_checks_override"]
    code, out = _run(["gh", "pr", "checks", str(pr), "--json", "name,bucket"], cwd)
    try:
        checks = json.loads(out)
    except (json.JSONDecodeError, ValueError):
        return None
    return checks if isinstance(checks, list) else None


def _run(args: list[str], cwd: str) -> tuple[int, str]:
    try:
        proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=15)
        return proc.returncode, proc.stdout
    except Exception:
        return 1, ""


def _last_message(payload: dict) -> str:
    try:
        if payload.get("last_assistant_message"):
            return str(payload["last_assistant_message"])
        if payload.get("messages"):
            assistant_msgs = [m for m in payload["messages"] if m.get("role") == "assistant"]
            if assistant_msgs:
                return str(assistant_msgs[-1].get("content", ""))
    except Exception:
        return ""
    return ""


def _paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def _tail(text: str) -> list[str]:
    """The final non-empty paragraph, plus the one before it when the final
    paragraph is a numbered list (a "Proceed to Task C?" followed by
    "1. Yes  2. No" is still a question, and the "?" is on the paragraph
    ABOVE the list -- checked per paragraph, not on the joined text)."""
    paras = _paragraphs(text)
    # Sprint 19 retrospective i2: a status footer ends every milestone message, and as the last paragraph it hid
    # any question above it, so the paragraph before a footer is the tail.
    if len(paras) >= 2 and FOOTER.match(paras[-1]) and "\n" not in paras[-1]:
        paras = paras[:-1]
    if not paras:
        return []
    tail = [paras[-1]]
    lines = [ln for ln in paras[-1].splitlines() if ln.strip()]
    if lines and all(NUMBERED_LINE.match(ln) for ln in lines) and len(paras) >= 2:
        tail.insert(0, paras[-2])
    return tail


def cites_criterion(message: str) -> bool:
    return any(p.search(message) for p in CRITERION_PATTERNS)


def ends_in_procedural_question(message: str) -> bool:
    tail = _tail(message)
    if not tail:
        return False
    if any(p.rstrip().endswith("?") or ITEM_QUESTION.search(p) for p in tail):
        return True
    joined = "\n\n".join(tail)
    return any(p.search(joined) for p in QUESTION_PATTERNS)


# F151 (Sprint 19 Task A): every q and i is stored in full before it is shown, and re-asked from the file.
DECISIONS_FROM_SPRINT = 19
ENTRY_HEADING = re.compile(r"(?m)^## ([qi]\d+)\.\s+\S.*$")
ANSWER_LINE = re.compile(r"(?m)^- \*\*Answer\b")
# An item title at a line start: "q1. Title", "## q1.", "**q1. Title**", "**q1**. Title", "- q1. Title",
# "1. q1. Title", any case (the fresh-eyes review of f5f0e58 found the bullet, numbered and bold-id forms missed).
ASKED_ITEM = re.compile(r"(?im)^[ \t]*(?:(?:-|\d+[.)])[ \t]+)?(?:#{1,6}[ \t]*)?\**[ \t]*([qi]\d+)\**\.[ \t]*\**[ \t]*\S")
RECOMMENDATION = re.compile(r"\((?:Recommendation|Recommended)\)", re.IGNORECASE)
# F158 (team lead, 2026-11-29): a request for an answer that names an open item inside a sentence is an ask too.
# Two Sprint 19 messages asked for q12's answer with a three-line summary and "Answer "q12. a"", and passed.
ANSWER_REQUEST = re.compile(r"\banswer\s+(?:with\b|\"?[qi]\d)|\byour\s+(?:answer|decision|call)\b"
                            r"|\bwaits?\s+(?:on|for)\s+your\b|\ball as recommended\b", re.IGNORECASE)


def decisions_entries(text: str) -> dict[str, tuple[str, bool]]:
    """id -> (the entry's full text, open?) for each "## q1. Title" entry of a DECISIONS file. An entry is the
    heading and the list lines under it ("- ..." or indented); the first other non-blank line (a later heading,
    a note after the last entry) ends it. An entry is open until a "- **Answer" line is written under it."""
    lines = text.splitlines()
    out, i = {}, 0
    while i < len(lines):
        m = ENTRY_HEADING.match(lines[i])
        if not m:
            i += 1
            continue
        body = [lines[i]]
        i += 1
        while i < len(lines) and (not lines[i].strip() or lines[i][:1] in ("-", " ", "\t")):
            body.append(lines[i])
            i += 1
        entry = "\n".join(body).strip()
        out[m.group(1)] = (entry, not ANSWER_LINE.search(entry))
    return out


# Sprint 19 retrospective i2 (team lead, 2026-11-30: "Is there a question, decision or improvement you are trying to
# ask? how should you ask it?"): from Sprint 19 on, in every phase, a choice put to the team lead in prose is blocked.
# The message that asked it ended "Tell me how to continue. For example: ...", which no check read as an ask.
PROSE_ASK = QUESTION_PATTERNS + [
    re.compile(r"(?i)\btell\s+me\s+(how|which|whether|if|what)\b"),
    re.compile(r"(?i)\bshould\s+i\b"),
]


def prose_ask_error(message: str, sprint: int) -> str | None:
    """The asking words when the message's last paragraph asks a choice in prose and carries no titled item."""
    if sprint < DECISIONS_FROM_SPRINT or (RECOMMENDATION.search(message) and ASKED_ITEM.search(message)):
        return None
    tail = _tail(message)
    if any(p.rstrip().endswith("?") for p in tail):
        return "a question mark"
    joined = "\n\n".join(tail)
    hit = next((m for m in (p.search(joined) for p in PROSE_ASK) if m), None)
    return f'"{hit.group(0)}"' if hit else None


def _flat(text: str) -> str:
    return " ".join(re.sub(r"[*#]", "", text).split())


def decisions_error(message: str, repo: Path, sprint: int) -> str | None:
    """A reason when the message asks an item that is not stored, leaves out an open entry, or shows an entry
    changed; None when it asks nothing, or for a sprint before DECISIONS_FROM_SPRINT."""
    if sprint < DECISIONS_FROM_SPRINT:
        return None
    path = repo / "docs" / "sprints" / f"SPRINT_{sprint}_DECISIONS.md"
    titled = RECOMMENDATION.search(message) and ASKED_ITEM.search(message)
    if not titled and not ANSWER_REQUEST.search(message):
        return None
    asked = sorted({i.lower() for i in ASKED_ITEM.findall(message)}) if RECOMMENDATION.search(message) else []
    if titled and not path.exists():
        return f"it asks {', '.join(asked)}, and {path.name} does not exist; write each item there first"
    try:
        entries = decisions_entries(path.read_text(encoding="utf-8")) if path.exists() else {}
    except (OSError, UnicodeDecodeError) as ex:
        return f"{path.name} cannot be read ({type(ex).__name__}), so no item can be checked against it"
    # F158: an answer requested for an open item named anywhere in the message, not only under its title.
    named = {i for i, (_, open_) in entries.items() if open_ and re.search(rf"(?i)\b{i}\b", message)}
    if not titled and not named:
        return None
    flat = _flat(message)
    problems = [f"{i} is not stored in {path.name}" for i in asked if i not in entries]
    problems += [f"open entry {i} is left out" for i, (_, open_) in entries.items() if open_ and i not in asked]
    # Only an open entry must be pasted whole: a line that reports an answered item ("q1. a, applied") is not a
    # re-ask (the fresh-eyes review of f5f0e58).
    problems += [f"{i} differs from its stored text (a 'Changed since asked' line is part of it)"
                 for i, (body, open_) in entries.items() if open_ and i in asked and _flat(body) not in flat]
    return "; ".join(problems) or None


# F158 (team lead, 2026-11-29): "always present the sprint plan for approval". A message that asks for the plan's
# approval, before it is approved, shows every task of the plan's Tasks table, never a pointer to the plan file.
PLAN_APPROVAL_REQUEST = re.compile(r"\bplan approved\b|\bapprove (?:the|this) (?:sprint )?plan\b|\bplan approval\b",
                                   re.IGNORECASE)
TASK_ROW = re.compile(r"(?m)^\|\s*[A-Z]\d?\s*\|\s*\*\*(.+?)\*\*")


def plan_tasks(text: str) -> list[str]:
    """The bold title of each row of the plan's "## Tasks" table ("| A | **F151, every question ...** ...")."""
    m = re.search(r"(?ms)^## Tasks\b(.*?)(?=^## |\Z)", text)
    return TASK_ROW.findall(m.group(1)) if m else []


def plan_error(message: str, repo: Path, current: dict, sprint: int) -> str | None:
    """A reason when the message asks for plan approval without showing every task of the plan; None when it
    does not ask, or the plan is already approved."""
    if current.get("plan_approved") is True or not PLAN_APPROVAL_REQUEST.search(message):
        return None
    plan = repo / str(current.get("plan_doc") or f"docs/sprints/SPRINT_{sprint}_PLAN.md")
    try:
        tasks = plan_tasks(plan.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return f"{plan.name} cannot be read; write the plan, then show it in full"
    if not tasks:
        return f"{plan.name} has no \"## Tasks\" table with a bold title in each row, so the plan cannot be checked"
    flat = _flat(message)
    missing = [t for t in tasks if _flat(t) not in flat]
    return f"the plan's tasks {', '.join(_flat(t) for t in missing)} are not shown" if missing else None


def _current_sprint(repo: Path) -> dict:
    """current_sprint from sprint_status.json, or {} when it cannot be read."""
    try:
        current = json.loads((repo / ".claude" / "sprint_status.json").read_text(encoding="utf-8"))["current_sprint"]
    except Exception:
        return {}
    return current if isinstance(current, dict) else {}


def _in_window(repo: Path) -> tuple[bool, str]:
    """(inside_window, reason). Every failure to establish the window is an
    allow: the hook fires only on a state it can positively read."""
    status_path = repo / ".claude" / "sprint_status.json"
    if not status_path.exists():
        return False, "no sprint_status.json"
    try:
        status = json.loads(status_path.read_text(encoding="utf-8"))
        current = status["current_sprint"]
    except Exception:
        return False, "sprint_status.json unreadable"
    if not isinstance(current, dict):
        return False, "current_sprint is not an object"
    if current.get("plan_approved") is not True:
        return False, "plan not approved"
    phase = str(current.get("status") or "")
    if phase_number(phase) != WINDOW_PHASE:
        return False, f"status {phase!r} is outside Phase 4"
    plan_doc = current.get("plan_doc")
    if not plan_doc or not (repo / str(plan_doc)).exists():
        return False, "plan_doc missing"
    return True, f"plan approved, status {phase}, {plan_doc} present"


def main() -> int:
    raw = sys.stdin.read()
    if not raw or not raw.strip():
        return 0
    try:
        payload = json.loads(raw)
    except (json.JSONDecodeError, ValueError):
        return 0
    if not isinstance(payload, dict):
        return 0

    cwd = str(payload.get("cwd") or Path.cwd())
    if payload.get("repo_override"):
        cwd = str(payload["repo_override"])
    repo = Path(cwd)

    message = _last_message(payload)
    if not message:
        return 0

    try:
        now = datetime.fromisoformat(str(payload["now_override"])) if payload.get("now_override") \
            else datetime.now()
    except ValueError:
        now = datetime.now()
    wrong = footer_error(message, now)
    if wrong:
        print(
            "[BLOCKED by block_procedural_question_stop hook: status footer]\n"
            "\n"
            f"The last line is a status footer, and {wrong}.\n"
            "\n"
            "Run the script and end the message with its output, unchanged\n"
            "(global CLAUDE.md, Status Footer; Sprint 9 retrospective I1):\n"
            "\n"
            '    powershell -NoProfile -ExecutionPolicy Bypass -File "C:/Users/kimme/.claude/scripts/status-footer.ps1"\n'
            "\n"
            "Never type a footer by hand or carry one forward from an earlier message.",
            file=sys.stderr,
        )
        return 2

    branch_override = payload.get("branch_override")
    if branch_override:
        branch = str(branch_override).strip()
    else:
        _, out = _run(["git", "-C", cwd, "branch", "--show-current"], cwd)
        branch = out.strip()
    if not branch:
        return 0
    if "allow_stop_hook_bypass" in branch:
        return 0
    sprint_match = BRANCH_PATTERN.match(branch)
    if not sprint_match:
        return 0

    stored = decisions_error(message, repo, int(sprint_match.group(1)))
    if stored:
        print(
            "[BLOCKED by block_procedural_question_stop hook: DECISIONS file]\n"
            "\n"
            f"This message asks for a decision, and {stored}.\n"
            "\n"
            "F151 (team lead, 2026-11-22): every q and i is written in full to\n"
            "docs/sprints/SPRINT_N_DECISIONS.md BEFORE it is shown, and every message\n"
            "that needs an answer re-shows EVERY open entry, pasted from the file\n"
            "unchanged. A fact that changed goes in a dated \"Changed since asked\"\n"
            "note under the entry, never an edit of the entry.\n"
            "\n"
            "Bypass (team-lead-sanctioned only): rename the branch to include\n"
            "allow_stop_hook_bypass.",
            file=sys.stderr,
        )
        return 2

    prose = prose_ask_error(message, int(sprint_match.group(1)))
    if prose:
        print(
            "[BLOCKED by block_procedural_question_stop hook: question in prose]\n"
            "\n"
            f"The last paragraph asks the team lead a choice in prose ({prose}), with no q or i item.\n"
            "\n"
            "Sprint 19 retrospective i2 (team lead, 2026-11-30): a question, decision or\n"
            "improvement is an i1/q1 item in the shape of SPRINT_RETROSPECTIVE.md, written in\n"
            "full to docs/sprints/SPRINT_N_DECISIONS.md BEFORE it is shown, then pasted whole.\n"
            "A report that asks nothing ends in a statement. The status footer does not hide\n"
            "the paragraph above it.\n"
            "\n"
            "Bypass (team-lead-sanctioned only): rename the branch to include\n"
            "allow_stop_hook_bypass.",
            file=sys.stderr,
        )
        return 2

    status = _current_sprint(repo)
    unshown = plan_error(message, repo, status, int(sprint_match.group(1)))
    if unshown:
        print(
            "[BLOCKED by block_procedural_question_stop hook: plan approval]\n"
            "\n"
            f"This message asks for plan approval, and {unshown}.\n"
            "\n"
            "F158 (team lead, 2026-11-29): \"always present the sprint plan for\n"
            "approval\". The message that asks for Phase 3.7 approval shows the plan\n"
            "in full: every task with its scope and estimate, the sequence, the\n"
            "total and the cut line. Never a pointer to SPRINT_N_PLAN.md.\n"
            "\n"
            "Bypass (team-lead-sanctioned only): rename the branch to include\n"
            "allow_stop_hook_bypass.",
            file=sys.stderr,
        )
        return 2

    pr = status.get("pr")
    if phase_number(str(status.get("status") or "")) in CI_PHASES and isinstance(pr, int):
        checks = _pr_checks(payload, pr, cwd)
        failing = ci_error(checks) if checks else None
        if failing and not any(p.search(message) for p in CI_ESCAPE_PATTERNS):
            print(
                "[BLOCKED by block_procedural_question_stop hook: CI]\n"
                "\n"
                f"PR #{pr} has checks that are not green: {failing}.\n"
                "\n"
                "From the Manual Validation hand-over to gh pr ready, nothing reaches the\n"
                "team lead while CI is red or still running (Sprint 9 retrospective I7).\n"
                f"Wait with `gh pr checks {pr} --watch`; fix a failure first, then reply.\n"
                "A failure you cannot fix is reported as a stop: cite the criterion\n"
                "(\"Criterion 2: BLOCKED -- CI ...\") and name the failing check.\n"
                "\n"
                "Bypass (team-lead-sanctioned only): rename the branch to include\n"
                "allow_stop_hook_bypass.",
                file=sys.stderr,
            )
            return 2

    inside, reason = _in_window(repo)
    if not inside:
        return 0

    if cites_criterion(message):
        return 0
    if not ends_in_procedural_question(message):
        return 0

    print(
        "[BLOCKED by block_procedural_question_stop hook]\n"
        "\n"
        f"The sprint is inside the auto-advance window ({reason}) and the final\n"
        "message ends in a procedural question with no stopping criterion cited.\n"
        "\n"
        "SPRINT_EXECUTION_WORKFLOW.md Invariant 1: between Phase 3.7 approval and\n"
        "Phase 5 manual validation, do NOT ask permission at task or phase\n"
        "boundaries. State the next action in one sentence and execute it.\n"
        "\n"
        "If a stop is genuinely required, say which SPRINT_STOPPING_CRITERIA.md\n"
        "criterion applies, by number (\"Criterion 2: BLOCKED ...\", a \"STOP:\"\n"
        "template, or a \"Class 1/2/3 decision\" in the shape of SPRINT_RETROSPECTIVE.md\n"
        "\"Presenting improvements, questions and decisions\"), and\n"
        "the hook allows the stop. \"Confirming the next step\" is not a criterion.\n"
        "\n"
        "Bypass (team-lead-sanctioned only): rename the branch to include\n"
        "allow_stop_hook_bypass.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
