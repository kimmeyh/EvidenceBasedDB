"""Behavioral tests for .claude/hooks/block_procedural_question_stop.py
(Sprint 4 Task I, F15): the auto-advance-window Stop hook.

Every case runs the real hook as a subprocess with a programmatically built
JSON payload (QUALITY_STANDARDS.md amendment 2026-09-16: never a shell
pipe), against a scratch repository built in tmp_path via repo_override and
branch_override -- never this repository's own sprint_status.json.

FIXTURE SET. BLOCK_MESSAGES and ALLOW_MESSAGES are this repository's own
near-violations and legitimate stops, in the shape the master plan's F15
card asked for (an EvidenceBasedDB-specific set, not the source
repository's). The block side is the auto-advance failure class this
repository already lived through with AskUserQuestion in Sprint 2; the
allow side is every sanctioned stop shape from SPRINT_STOPPING_CRITERIA.md
and SPRINT_EXECUTION_WORKFLOW.md.

WHAT THESE TESTS WOULD NOT CATCH: a procedural question phrased outside the
fixture vocabulary (the hook is pattern-based, so "Thoughts?" ending a
paragraph is caught but "Awaiting your go-ahead." with no question mark is
not), and a message that names a criterion it does not actually meet -- the
hook checks that a criterion is CITED, not that it applies.

Verified by injection, 2026-09-19: inserting `return 0` as the first
statement of main() in block_procedural_question_stop.py turned 12 of 34
tests red (returncode 0 != 2): all ten BLOCK_MESSAGES cases of
test_blocks_a_procedural_question_inside_the_window,
test_blocks_when_the_final_paragraph_is_a_numbered_list_after_a_question
and test_reads_the_messages_list_when_last_assistant_message_is_absent.
The 22 allow-direction cases stayed green, as they must under a hook that
allows everything. Restoring the file (diff against the backup empty)
returned the module to 34 passed.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "block_procedural_question_stop.py"

SPRINT_BRANCH = "feature/20260919_Sprint_4"

# Inside the window, each of these must BLOCK: a procedural question at a
# task or phase boundary, with no criterion cited.
BLOCK_MESSAGES = [
    # 1. the plain confirm-the-next-task question
    "Task B is complete and the suite is green (236 passed).\n\n"
    "Shall I proceed to Task C?",
    # 2. asking whether to proceed, as a yes/no numbered list with no Class named
    "Task B is done. Next up is Task C (the F16 hook).\n\n"
    "Should I proceed?\n\n1. Yes\n2. No",
    # 3. "want me to"
    "The F16 hook is written and its tests pass.\n\n"
    "Do you want me to register it in settings.json now?",
    # 4. shall I close the issue
    "PR body updated with Task A's evidence.\n\nShall I close the issue?",
    # 5. bare "Next:" with nothing after it
    "Tasks A and B are committed.\n\nNext:",
    # 6. let me know if
    "Task D's migration ran clean on the 46 papers.\n\n"
    "Let me know if you want me to continue with D3.",
    # 7. ready to proceed
    "Everything for Task E is staged and green. Ready to proceed to Task F.",
    # 8. would you like
    "The three hooks are registered.\n\n"
    "Would you like me to run the full suite before moving on?",
    # 9. a rhetorical-looking but still procedural final question
    "The export regenerated identically.\n\nOK to commit?",
    # 10. phase boundary rather than task boundary
    "All Phase 4 tasks are complete.\n\nShould I go ahead and start Phase 5 now?",
]

# Inside the window, each of these must ALLOW: a named criterion, a
# sanctioned stop shape, or a plain status line with no question at all.
ALLOW_MESSAGES = [
    # 1. Criterion 2 BLOCKED report
    "STOP: Criterion 2 BLOCKED\n"
    "Status: Tasks A-C done; Task D blocked\n"
    "Reason: the Crossref API returns 403 through the proxy after three attempts\n"
    "Action taken: documented in #34\n"
    "Next steps: needs the proxy allowlist updated\n"
    "Team-lead decision needed: which path?",
    # 2. Class 3 numbered decision
    "This would change scope: Task G's true size is 2x the estimate. "
    "Class 3 decision, Criterion 3.\n\n"
    "1. Reduce elsewhere\n2. Extend the sprint\n3. Defer Task G",
    # 3. Phase 5 validation handover
    "Manual Validation plan for Sprint 4. Walk each item and reply with the "
    "number of any that fails:\n\n"
    "1. Run pytest -q\n2. Open export/papers.md\n3. Check the three hooks fire\n\n"
    "Let me know if any item fails.",
    # 4. mid-sprint status line stating the next action in one sentence
    "Task B is complete and green. Next: Task C, implementing the F16 hook.",
    # 5. Stopping criterion N, spelled long
    "Stopping criterion 4 applies: the migration exposed a defect in the "
    "existing anchor convention. Fixing now with a regression test.\n\n"
    "Should I also backlog the wider audit?",
    # 6. blocked precondition phrasing
    "Task F cannot start: blocked precondition, the ADR-0005 amendment "
    "is not yet approved. Continuing with Task H meanwhile. Approve?",
    # 7. Class 1 design decision
    "This would change an ACCEPTED ADR's spine: Class 1 decision. "
    "Should I proceed?\n\n1. Yes, as a dated amendment\n2. No",
    # 8. a report ending in a statement, not a question
    "All eleven tasks are complete; the suite is green; the PR body is "
    "updated. Handing over for Phase 5.",
    # 9. Criterion 7, precedence case
    "Criterion 7: a committed record's provenance is invalidated. Stopping "
    "and waiting; two alternatives below.\n\n1. Amend\n2. Re-export",
    # 10. the word BLOCKED alone marks a sanctioned stop
    "Task I is BLOCKED on a decision only the team lead can make. "
    "Continuing with Task J. Which reason wording do you prefer?",
]


def _scratch_repo(tmp_path: Path, status: dict | None, plan_doc: bool = True) -> Path:
    repo = tmp_path / "repo"
    (repo / ".claude").mkdir(parents=True)
    (repo / "docs" / "sprints").mkdir(parents=True)
    if status is not None:
        (repo / ".claude" / "sprint_status.json").write_text(json.dumps(status), encoding="utf-8")
    if plan_doc:
        (repo / "docs" / "sprints" / "SPRINT_4_PLAN.md").write_text("plan", encoding="utf-8")
    return repo


def _status(**over) -> dict:
    base = {
        "current_sprint": {
            "number": 4,
            "branch": SPRINT_BRANCH,
            "status": "phase_4_execution",
            "plan_doc": "docs/sprints/SPRINT_4_PLAN.md",
            "pr": 30,
            "plan_approved": True,
            "github_issues": [31, 32],
        }
    }
    base["current_sprint"].update(over)
    return base


def _run_hook(repo: Path, branch: str, message: str) -> subprocess.CompletedProcess:
    payload = {
        "repo_override": str(repo),
        "branch_override": branch,
        "last_assistant_message": message,
    }
    return subprocess.run(
        [sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True
    )


@pytest.mark.parametrize("message", BLOCK_MESSAGES)
def test_blocks_a_procedural_question_inside_the_window(tmp_path, message):
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, SPRINT_BRANCH, message)
    assert proc.returncode == 2, f"expected block for {message!r}: {proc.stderr}"
    assert "auto-advance window" in proc.stderr
    assert "SPRINT_STOPPING_CRITERIA" in proc.stderr


@pytest.mark.parametrize("message", ALLOW_MESSAGES)
def test_allows_a_sanctioned_stop_inside_the_window(tmp_path, message):
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, SPRINT_BRANCH, message)
    assert proc.returncode == 0, f"expected allow for {message!r}: {proc.stderr}"


def test_blocks_when_the_final_paragraph_is_a_numbered_list_after_a_question(tmp_path):
    """The question sits one paragraph above the "1. Yes 2. No" list; the
    hook must read past the list to find it."""
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, SPRINT_BRANCH, "Task B done.\n\nProceed to Task C?\n\n1. Yes\n2. No")
    assert proc.returncode == 2


@pytest.mark.parametrize("message", [
    "Task B done.\n\nProceed to Task C?\n\n- a. (Recommendation) Yes. Pro: on time.\n- b. No",
    "Task B done.\n\nq1. Proceed to Task C?\n- a. (Recommendation) Yes.\n- b. No.",
])
def test_blocks_a_question_in_the_lettered_shape(tmp_path, message):
    """The 2026-11-07 shape (docs/SPRINT_RETROSPECTIVE.md) asks with lettered options, and puts a q1 title and its
    options in one paragraph; both still read as a question (review of the format change). Proven red 2026-11-07:
    with NUMBERED_LINE back to digits only and ITEM_QUESTION unused (INJECTED), both messages were allowed."""
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, SPRINT_BRANCH, message)
    assert proc.returncode == 2, f"expected block for {message!r}"


def test_allows_the_same_question_before_plan_approval(tmp_path):
    """Before 3.7 approval, asking is REQUIRED (Invariant 1)."""
    repo = _scratch_repo(tmp_path, _status(plan_approved=False, status="phase_3_planning", pr=None))
    proc = _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0])
    assert proc.returncode == 0


@pytest.mark.parametrize("phase", ["Phase 4.1 Execution -- Task C next", "phase_4_execution"])
def test_blocks_in_either_status_form_of_phase_4(tmp_path, phase):
    """Sprint 7 retrospective I6: the status reads "Phase n.n Name", the
    footer's format. Proven to fail by injection, 2026-10-10: with the
    window check restored to `startswith("phase_4")`, the "Phase 4.1
    Execution" case was allowed (exit 0) and this test went red."""
    repo = _scratch_repo(tmp_path, _status(status=phase))
    proc = _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0])
    assert proc.returncode == 2, proc.stderr


@pytest.mark.parametrize("phase", ["phase_5_validation", "phase_7_retrospective_complete", "phase_1_refinement",
                                   "Phase 5.3 Manual Validation", "Phase 1.1 Backlog Refinement",
                                   "Phase 40.1 Made Up", "phase_40_made_up"])
def test_allows_the_same_question_outside_phase_4(tmp_path, phase):
    """From validation onward, asking is CORRECT (Invariant 1)."""
    repo = _scratch_repo(tmp_path, _status(status=phase))
    proc = _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0])
    assert proc.returncode == 0


def test_allows_when_the_plan_doc_is_missing(tmp_path):
    repo = _scratch_repo(tmp_path, _status(), plan_doc=False)
    proc = _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0])
    assert proc.returncode == 0


def test_allows_when_sprint_status_is_missing_or_unreadable(tmp_path):
    repo = _scratch_repo(tmp_path, None)
    assert _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0]).returncode == 0
    (repo / ".claude" / "sprint_status.json").write_text("{not json", encoding="utf-8")
    assert _run_hook(repo, SPRINT_BRANCH, BLOCK_MESSAGES[0]).returncode == 0


@pytest.mark.parametrize("branch", ["main", "develop", "feature/no-sprint-here"])
def test_does_not_fire_off_a_sprint_branch(tmp_path, branch):
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, branch, BLOCK_MESSAGES[0])
    assert proc.returncode == 0


def test_bypass_token_in_the_branch_name_allows_the_stop(tmp_path):
    repo = _scratch_repo(tmp_path, _status())
    proc = _run_hook(repo, "feature/20260919_Sprint_4_allow_stop_hook_bypass", BLOCK_MESSAGES[0])
    assert proc.returncode == 0


def test_reads_the_messages_list_when_last_assistant_message_is_absent(tmp_path):
    repo = _scratch_repo(tmp_path, _status())
    payload = {
        "repo_override": str(repo),
        "branch_override": SPRINT_BRANCH,
        "messages": [
            {"role": "user", "content": "go"},
            {"role": "assistant", "content": BLOCK_MESSAGES[0]},
        ],
    }
    proc = subprocess.run(
        [sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True
    )
    assert proc.returncode == 2


def test_malformed_payload_fails_open():
    proc = subprocess.run(
        [sys.executable, str(HOOK)], input="not valid json {{{", capture_output=True, text=True
    )
    assert proc.returncode == 0


def test_empty_message_fails_open(tmp_path):
    repo = _scratch_repo(tmp_path, _status())
    assert _run_hook(repo, SPRINT_BRANCH, "").returncode == 0


# Sprint 9 retrospective I1: a footer-shaped last line must match the clock.
NOW = "2026-10-15T15:37:00"


def _run_footer(repo: Path, message: str, branch: str = "develop") -> subprocess.CompletedProcess:
    payload = {"repo_override": str(repo), "branch_override": branch,
               "last_assistant_message": message, "now_override": NOW}
    return subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload),
                          capture_output=True, text=True)


@pytest.mark.parametrize("footer", [
    "10/15/2026 3:58pm | Sprint 9 Phase 5.3 Manual Validation",  # Sprint 9's own case
    "10/15/2026 3:37am | Sprint 9 Phase 5.3 Manual Validation",  # am for pm
    "10/14/2026 3:37pm | Sprint 9 Phase 5.3 Manual Validation",  # carried forward a day
    "`10/15/2026 2:46pm | Sprint 9 Phase 5.3 Manual Validation`",
])
def test_blocks_a_footer_off_the_clock_on_any_branch(tmp_path, footer):
    """Proven to fail by injection, 2026-10-17: with the footer check's
    `return 2` made `pass`, all four cases were allowed (exit 0) and went
    red; restored, green. The Sprint 9 footers at 3:48 and 3:58 against the
    script's 3:37 are the first case."""
    repo = _scratch_repo(tmp_path, None)
    proc = _run_footer(repo, f"Report.\n\n{footer}")
    assert proc.returncode == 2, proc.stderr
    assert "status-footer.ps1" in proc.stderr


@pytest.mark.parametrize("message", [
    "Report.\n\n10/15/2026 3:37pm | Sprint 9 Phase 5.3 Manual Validation",
    "Report.\n\n10/15/2026 3:41pm | Sprint 9 Phase 5.3 Manual Validation",  # inside tolerance
    "Report with no footer at all.",
    "A footer quoted mid-message, 10/01/2026 1:00pm | Sprint 9, is not the last line.\n\nDone.",
])
def test_allows_a_true_footer_or_none(tmp_path, message):
    repo = _scratch_repo(tmp_path, None)
    proc = _run_footer(repo, message)
    assert proc.returncode == 0, proc.stderr


# Sprint 9 retrospective I7: from the hand-over to gh pr ready, CI must be green.
GREEN = [{"name": "test", "bucket": "pass"}, {"name": "lint", "bucket": "skipping"}]


def _run_ci(repo: Path, checks, branch: str = SPRINT_BRANCH,
            message: str = "Manual Validation hand-over.") -> subprocess.CompletedProcess:
    payload = {"repo_override": str(repo), "branch_override": branch, "last_assistant_message": message}
    if checks != "no override":
        payload["ci_checks_override"] = checks
    return subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload),
                          capture_output=True, text=True)


@pytest.mark.parametrize("phase", ["Phase 5.3 Manual Validation", "Phase 6.3 PR", "Phase 7.7 Retrospective"])
@pytest.mark.parametrize("bucket", ["fail", "pending", "cancel"])
def test_blocks_a_stop_while_ci_is_not_green_from_phase_5_to_7(tmp_path, phase, bucket):
    """Proven to fail by injection, 2026-10-18: with the CI block's `return 2`
    made `pass`, all nine cases were allowed (exit 0) and went red; restored,
    green. Sprint 9's case: CI was red through the Manual Validation hand-over."""
    repo = _scratch_repo(tmp_path, _status(status=phase))
    proc = _run_ci(repo, [GREEN[0], {"name": "test (3.12)", "bucket": bucket}])
    assert proc.returncode == 2, proc.stderr
    assert "gh pr checks 30 --watch" in proc.stderr


@pytest.mark.parametrize("phase,checks,branch", [
    ("Phase 5.3 Manual Validation", GREEN, SPRINT_BRANCH),  # green
    ("Phase 5.3 Manual Validation", None, SPRINT_BRANCH),  # unreadable: never trap the session
    ("Phase 5.3 Manual Validation", [], SPRINT_BRANCH),  # no checks yet
    ("Phase 4.1 Execution", [{"name": "test", "bucket": "fail"}], SPRINT_BRANCH),  # before hand-over
    ("Phase 8.1 Delivery", [{"name": "test", "bucket": "fail"}], SPRINT_BRANCH),  # after merge
    ("Phase 5.3 Manual Validation", [{"name": "test", "bucket": "fail"}], "develop"),  # not a sprint branch
])
def test_allows_a_stop_when_ci_is_green_unreadable_or_out_of_scope(tmp_path, phase, checks, branch):
    repo = _scratch_repo(tmp_path, _status(status=phase))
    proc = _run_ci(repo, checks, branch)
    assert proc.returncode == 0, proc.stderr


def test_allows_a_stop_when_gh_itself_cannot_read_the_checks(tmp_path):
    """The real fail-open path (PR #88 review, 2026-10-18): no override, so
    the hook runs gh in a scratch folder that is not a repository; gh prints
    no JSON, and the stop is allowed."""
    repo = _scratch_repo(tmp_path, _status(status="Phase 5.3 Manual Validation"))
    assert _run_ci(repo, "no override").returncode == 0


@pytest.mark.parametrize("message", [
    "Criterion 2: BLOCKED -- CI fails on an Actions outage (test: fail).",
    "STOP: the CI run was cancelled and cannot be re-run from here.",
])
def test_a_stop_that_cites_a_criterion_reports_a_ci_failure(tmp_path, message):
    """PR #88 review, 2026-10-18: a failure Claude cannot fix must be
    reportable. Proven to fail by injection, 2026-10-18: with the escape
    removed from the CI condition, both cases were blocked (exit 2)."""
    repo = _scratch_repo(tmp_path, _status(status="Phase 5.3 Manual Validation"))
    proc = _run_ci(repo, [{"name": "test", "bucket": "fail"}], message=message)
    assert proc.returncode == 0, proc.stderr


# F151 (Sprint 19 Task A): from Sprint 19 on, a message that asks a q or an i re-shows every open entry of
# docs/sprints/SPRINT_N_DECISIONS.md, pasted unchanged, and asks nothing that is not stored there.
S19_BRANCH = "feature/20261124_Sprint_19"
OPEN_Q1 = ("## q1. Which list comes first\n"
           "- Asked: 2026-11-25\n"
           "- What it is: the order of the reading list.\n"
           "- Options:\n"
           "  - **a. (Recommendation)** Never-read first.\n"
           "    - Pro: new claims.\n"
           "  - **b.** Read in part first.\n"
           "    - Pro: fewer gaps.\n")
ANSWERED_Q2 = ("## q2. Where the list lives\n"
               "- Asked: 2026-11-25\n"
               "- Options:\n"
               "  - **a. (Recommendation)** A script.\n"
               "  - **b.** A page.\n"
               '- **Answer** (team lead, 2026-11-25): "a"\n')


def _decisions_repo(tmp_path: Path, text: str | None) -> Path:
    repo = _scratch_repo(tmp_path, _status(number=19, status="Phase 3.7 Plan Approval", pr=None,
                                           plan_doc="docs/sprints/SPRINT_4_PLAN.md"))
    if text is not None:
        (repo / "docs" / "sprints" / "SPRINT_19_DECISIONS.md").write_text(text, encoding="utf-8")
    return repo


def _shown(entry: str) -> str:
    """The entry as a message shows it: the heading in bold instead of "##"."""
    head, rest = entry.split("\n", 1)
    return f"**{head[3:]}**\n{rest}"


@pytest.mark.parametrize("message, why", [
    ("Done.\n\n" + _shown(OPEN_Q1).replace("Never-read first", "Never read first"), "differs"),
    ("Done.\n\n" + _shown(ANSWERED_Q2), "open entry q1 is left out"),
    ("Done.\n\n" + _shown(OPEN_Q1) + "\n**q3. A new question**\n- Options:\n  - **a. (Recommendation)** Yes\n",
     "q3 is not stored"),
])
def test_blocks_a_question_not_pasted_from_the_decisions_file(tmp_path, message, why):
    """Proven to fail by injection, 2026-11-25: with `return None` as the first statement of decisions_error,
    all four blocking cases here allowed the stop (exit 0)."""
    repo = _decisions_repo(tmp_path, OPEN_Q1 + "\n" + ANSWERED_Q2)
    proc = _run_hook(repo, S19_BRANCH, message)
    assert proc.returncode == 2, f"expected a block ({why})"
    assert why in proc.stderr


def test_blocks_a_question_when_the_sprint_has_no_decisions_file(tmp_path):
    repo = _decisions_repo(tmp_path, None)
    proc = _run_hook(repo, S19_BRANCH, "Done.\n\n" + _shown(OPEN_Q1))
    assert proc.returncode == 2 and "does not exist" in proc.stderr


@pytest.mark.parametrize("message", [
    "Done.\n\n- **q3.** A new question\n  - a. (Recommendation) Yes\n",
    "Done.\n\n1. q3. A new question (Recommendation)\n",
    "Done.\n\n**q3**. A new question\n- a. (Recommended) Yes\n",
    "Done.\n\nQ3. A new question\n- a. (Recommendation) Yes\n",
])
def test_blocks_an_unstored_item_in_every_title_form(tmp_path, message):
    """The fresh-eyes review of f5f0e58: a bullet, a numbered line, a bold id, an upper-case Q and
    "(Recommended)" each slipped past the first pattern. Proven red: with the first ASKED_ITEM pattern restored,
    all four allowed the stop."""
    repo = _decisions_repo(tmp_path, OPEN_Q1 + "\n" + ANSWERED_Q2)
    proc = _run_hook(repo, S19_BRANCH, _shown(OPEN_Q1) + "\n" + message)
    assert proc.returncode == 2 and "q3 is not stored" in proc.stderr, proc.stderr


@pytest.mark.parametrize("branch, message", [
    (S19_BRANCH, "Task A is done.\n\n" + _shown(OPEN_Q1)),             # the open entry, pasted unchanged
    (S19_BRANCH, "q2. a was applied.\n\n" + _shown(OPEN_Q1)),          # a line reporting an answered item
    (S19_BRANCH, "Task A is done. q2 was answered a."),                 # asks nothing
    ("feature/20261113_Sprint_18", "Done.\n\n**q9. Old**\n- **a. (Recommendation)** Yes"),  # before Sprint 19
])
def test_allows_an_entry_pasted_unchanged_or_no_question(tmp_path, branch, message):
    # A note after the last entry is not part of it (the fresh-eyes review of f5f0e58).
    repo = _decisions_repo(tmp_path, ANSWERED_Q2 + "\n" + OPEN_Q1 + "\nA note added later.\n")
    proc = _run_hook(repo, branch, message)
    assert proc.returncode == 0, proc.stderr


# F158 (team lead, 2026-11-29): "always re-ask the full questions/decisions/improvements before asking for their
# answers". A request for an answer that names an open item inside a sentence is an ask, so every open entry must
# be pasted, as a titled ask must.
@pytest.mark.parametrize("message", [
    "The suite passes. Task D waits on q1.\n\n- a. (Recommendation) Never-read first.\n\nAnswer \"q1. a\".",
    "Task D still waits on your answer to q1. The full entry is in the DECISIONS file.",
    "q1 is open. Answer with one letter, or \"all as recommended\".",
])
def test_blocks_an_answer_request_that_names_an_open_item_without_pasting_it(tmp_path, message):
    """The two Sprint 19 messages of 2026-11-29 that asked for q12's answer with a summary and passed. Proven red
    2026-11-29: with `named` left out of decisions_error (INJECTED: `if not titled: return None`), all three
    allowed the stop."""
    repo = _decisions_repo(tmp_path, OPEN_Q1 + "\n" + ANSWERED_Q2)
    proc = _run_hook(repo, S19_BRANCH, message)
    assert proc.returncode == 2 and "open entry q1 is left out" in proc.stderr, proc.stderr


@pytest.mark.parametrize("message", [
    "Task D waits on q1.\n\n" + _shown(OPEN_Q1) + "\nAnswer \"q1. a\", or \"all as recommended\".",  # pasted whole
    "q2 was answered a and is applied. Task D continues.",                    # names an answered item, asks nothing
    "q1 is still open; I continue with Task E meanwhile.",                    # names an open item, asks nothing
])
def test_allows_an_answer_request_with_every_open_entry_pasted(tmp_path, message):
    repo = _decisions_repo(tmp_path, OPEN_Q1 + "\n" + ANSWERED_Q2)
    proc = _run_hook(repo, S19_BRANCH, message)
    assert proc.returncode == 0, proc.stderr


# Sprint 19 retrospective i2 (team lead, 2026-11-30): a choice asked in prose is blocked from Sprint 19 on, in every
# phase, and a status footer no longer hides the paragraph above it.
FOOTER_LINE = "11/30/2026 1:04pm | Sprint 19 Phase 5.3 Manual Validation"


def _run_at_footer_time(repo: Path, branch: str, message: str) -> subprocess.CompletedProcess:
    payload = {"repo_override": str(repo), "branch_override": branch, "last_assistant_message": message,
               "now_override": "2026-11-30T13:04:00", "ci_checks_override": []}
    return subprocess.run([sys.executable, str(HOOK)], input=json.dumps(payload), capture_output=True, text=True)


@pytest.mark.parametrize("message", [
    "Step 3 does not match.\n\nTell me how to continue. For example: finish the fix, or check step 3 first.",
    "The fix is half done.\n\nShould I finish it now or after step 3?\n\n" + FOOTER_LINE,
    "Done.\n\nDo you want the viewer changed too.\n\n" + FOOTER_LINE,
])
def test_blocks_a_choice_asked_in_prose_from_sprint_19_on(tmp_path, message):
    """The message of 2026-11-30 that ended "Tell me how to continue. For example: ...". Proven red 2026-11-30:
    with `return None` as the first statement of prose_ask_error (INJECTED), all three allowed the stop; with the
    footer skip removed from _tail (INJECTED), the two footer cases allowed it."""
    repo = _decisions_repo(tmp_path, ANSWERED_Q2)
    proc = _run_at_footer_time(repo, S19_BRANCH, message)
    assert proc.returncode == 2 and "question in prose" in proc.stderr, proc.stderr


@pytest.mark.parametrize("branch, message", [
    (S19_BRANCH, "Task A is done. Handing over.\n\n" + FOOTER_LINE),
    (S19_BRANCH, "Task D waits on q1.\n\n" + _shown(OPEN_Q1) + "\nAnswer \"q1. a\".\n\n" + FOOTER_LINE),
    (S19_BRANCH, "What was asked: \"should I proceed?\" is quoted mid-report.\n\nThe work continues."),
    ("feature/20261113_Sprint_18", "Done.\n\nTell me how to continue."),
])
def test_allows_a_report_a_titled_item_or_a_sprint_before_19(tmp_path, branch, message):
    repo = _decisions_repo(tmp_path, OPEN_Q1 + "\n" + ANSWERED_Q2 if "q1" in message else ANSWERED_Q2)
    proc = _run_at_footer_time(repo, branch, message)
    assert proc.returncode == 0, proc.stderr


def test_a_footer_does_not_hide_a_question_from_the_window_check(tmp_path):
    """Before i2, a Phase 4 question followed by the footer passed the auto-advance check. Proven red 2026-11-30
    with the footer skip removed from _tail (INJECTED)."""
    repo = _scratch_repo(tmp_path, _status())
    footer = "11/30/2026 1:04pm | Sprint 4 Phase 4.1 Execution"  # a Phase 4 footer; "Manual Validation" is a cited stop
    proc = _run_at_footer_time(repo, SPRINT_BRANCH, "Task C is done.\n\nShall I start Task D?\n\n" + footer)
    assert proc.returncode == 2 and "auto-advance window" in proc.stderr, proc.stderr


# F158: "always present the sprint plan for approval". Before approval, a message that asks for it shows every task.
PLAN = ("# Sprint 4 plan\n\n## Tasks\n\n| # | Task | Est |\n|---|---|---|\n"
        "| A | **F1, the first task.** Its scope. | 30m |\n"
        "| B | **F2, the second task.** Its scope. | 45m |\n\n## Risks\n\n| A | **Not a task.** |\n")


def _plan_repo(tmp_path: Path, approved: bool) -> Path:
    repo = _scratch_repo(tmp_path, _status(status="Phase 3.7 Plan Approval", plan_approved=approved))
    (repo / "docs" / "sprints" / "SPRINT_4_PLAN.md").write_text(PLAN, encoding="utf-8")
    return repo


@pytest.mark.parametrize("message", [
    "The plan is in docs/sprints/SPRINT_4_PLAN.md. Reply \"plan approved\" to start.",
    "Tasks:\n- F1, the first task. Its scope. 30m\n\nPlease approve the plan.",   # task B left out
])
def test_blocks_a_plan_approval_request_that_does_not_show_every_task(tmp_path, message):
    """Proven red 2026-11-29: with `return None` as the first statement of plan_error (INJECTED), both allowed the
    stop."""
    proc = _run_hook(_plan_repo(tmp_path, approved=False), SPRINT_BRANCH, message)
    assert proc.returncode == 2 and "plan approval" in proc.stderr and "F2, the second task." in proc.stderr, \
        proc.stderr


def test_allows_a_plan_shown_in_full_or_a_plan_already_approved(tmp_path):
    shown = "Tasks:\n- **F1, the first task.** Its scope. 30m\n- **F2, the second task.** 45m\n\nReply \"plan approved\"."
    assert _run_hook(_plan_repo(tmp_path, approved=False), SPRINT_BRANCH, shown).returncode == 0
    later = "Execution continues; the plan approval was recorded on 2026-11-24."
    assert _run_hook(_plan_repo(tmp_path / "b", approved=True), SPRINT_BRANCH, later).returncode == 0
    spec = importlib.util.spec_from_file_location("bpqs", HOOK)
    hook = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(hook)
    assert hook.plan_tasks(PLAN) == ["F1, the first task.", "F2, the second task."]  # the Risks table is not tasks
