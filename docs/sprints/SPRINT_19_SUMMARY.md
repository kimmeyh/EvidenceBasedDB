# Sprint 19 Summary: Questions Kept in Full, Free Ids, One Full Suite, and 60 Papers from One List

**Dates**: 2026-11-24 to 2026-11-30. **Branch**: `feature/20261124_Sprint_19`.
**PR**: #191 into develop. **Issues**: #192 to #197 (Tasks A to F).
Sources: the plan (`SPRINT_19_PLAN.md`), the decisions (`SPRINT_19_DECISIONS.md`), `git log`, the issues, the
retrospective (`SPRINT_19_RETROSPECTIVE.md`), `.claude/sprint_status.json`, and intake sections 82 to 84
(`docs/INTAKE_WORKFLOW.md`). Every count below is a snapshot as of the date it names.

## What shipped

- **F151 (Task A, #192).** Every q and i is written in full to `docs/sprints/SPRINT_N_DECISIONS.md` before it is
  shown; the Stop hook blocks a reply that asks an unstored item, leaves out an open one, or changes its text.
- **F150 (Task B, #193).** The full suite runs once per sprint, before the hand-over; `run_suite.py --changed` gates
  every other commit.
- **F155 (Task C, #194).** `store/assertion_ids.unique_assertion_id`: a new assertion id is free by construction;
  the checker refuses a taken id and names a near miss.
- **F114 with F57 (Task D, #195).** 456 papers joined the ledger; one ranked reading list; 60 papers read, reviewed
  and applied once on 2026-11-29 (3,292 assertions; a second apply wrote nothing). 56 full reads, 4 partial (QCi
  pages whose figures are remote images). Intake section 82.
- **F152 (Task E, #196).** 18 of the 20 "not held" HIGH items requoted and re-audited as held; the 2 Cyc items stay
  HIGH (q8 = a; F156 carded). Section 83.
- **F153 (Task F, #197).** 100 "held in part" items triaged: 95 short quotes, 2 overstatements, 3 undecided (F157
  carded). Section 84.
- **F158 (process).** The plan shown in full for approval and every open item re-asked in full, hook-enforced.

## Decisions

- Plan: q1 to q7 (2026-11-25), approved as amended.
- During execution: q8 to q11 (2026-11-28 and 29), applied as recommended and confirmed; q12 (2026-11-29): 36 stored
  HIGH set MODERATE, 3 MODERATE set LOW, through a settled-grade path that changes only a confirmed row's grade; q13
  (2026-11-29): the organizer's claim stays MODERATE (claim type corrected to "positive").
- q10 applied 2026-11-30: Sprint 18's 28 groups name their own reader prompt (2,715 notes, 30 read rows, 28 review
  files).
- Manual Validation (handed over 2026-11-30 03:47): q14 = a, 41 stored reasons given a period between "NOT upgraded"
  and the team lead's grade note (90d36be); q15 = a, `view.py paper` lists every read (19f0810); no blank line after
  an item's title (75a671c). Manual Validation complete 2026-11-30.
- Retrospective (2026-11-30): "Very Good" in every rated category; "none" for minor updates, backlog updates and
  open questions. i1 (validation steps run before the hand-over) and i2 (prose questions blocked) done; i3 skipped
  and tracked; i4 carded as F159.

Store (2026-11-30): 45,778 records, 43,404 assertions (13,412 HIGH, 130 MODERATE, 29,859 LOW, 1 VERY LOW, 2
ungraded); 2,374 papers (read 1,854). At the end of Sprint 18 (2026-11-22): 40,112 assertions, 12,528 HIGH.

## Actuals

Wall clock from `git log` and the status notes (local time). Plan estimate for A to F: about 554 minutes, plus about
1,540 agent minutes of reading in the background.

- Phase 1 to 3: 2026-11-24 16:36 to 2026-11-25 00:53 (plan approved).
- Tasks A to C: 2026-11-25 01:15 to 02:33. Task D's ledger and list: to 04:17; paused for a shutdown 2026-11-25.
- Resumed 2026-11-28 20:50: E and F committed 21:44 to 22:02; D's reads and reviews done 2026-11-29 00:30; D applied
  2026-11-30 01:32; q10 and the review fix 02:44; Phase 5 checks and the hand-over 03:47.
- Manual Validation fixes: 2026-11-30 10:43 to 13:52. Not estimated: its size followed the findings.

## Findings surfaced

- The first hand-over had 2 of 4 steps wrong: one never run, one whose output held a defect that was not seen.
  i1 runs every step and checks its promised output before the hand-over.
- A paper's "Checked against source" line is written once and goes stale; the reads are current (F159).
- Reviews of full reads lowered 39 stored grades (q12): a full read can find a grade too high, and the team lead's
  decision is now written through one checked path.
