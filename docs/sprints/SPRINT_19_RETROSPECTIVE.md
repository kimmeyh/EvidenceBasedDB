# Sprint 19 Retrospective: Questions Kept in Full, Free Ids, One Full Suite, and 60 Papers from One List

**Date**: 2026-11-30. **PR**: #191. Protocol: `docs/SPRINT_RETROSPECTIVE.md` (16 categories x 4 roles).
The team lead's feedback is recorded verbatim (combined Product Owner, Scrum Master and Lead Developer,
given as one line per category, and so repeated under each of the three roles). It opened with "Manual
Validation complete". Counts are a snapshot as of the date each names.

## Sprint 19 Retrospective Feedback

### 1. Effective while as Efficient as Reasonably Possible

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: All six tasks (A to F) and F158 delivered; Task D's 60 papers applied once (3,292 assertions; a second apply wrote nothing). The waste, in order of cost: the Manual Validation hand-over had 2 of 4 steps wrong (step 3 never run, step 2's run-together reason unseen), which cost q14, q15, three commits and a second hand-over; the 2026-11-25 shutdown and resume; one gate run lost to an edit made while it ran (i3).

### 2. Testing Approach

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Every new guard was proven red by injection, including the q14 join, the q15 viewer, i1's step check and i2's two hook changes. F150 held: one recorded full suite before the hand-over (1,822 passed, 1 failure, a missing changelog line, fixed), `--changed` for every later commit. The first recorded run was INVALID (files changed during it). One CI failure (a Linux path in `reading_list.local_copy`) was found by CI, not locally.

### 3. Effort Accuracy

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: The plan forecast about 554 minutes plus about 1,540 agent minutes of reading. Commits ran 2026-11-25 00:07 to 04:17, then (after the shutdown) 2026-11-28 20:50 to 2026-11-30 03:57 for the work and hand-over; Manual Validation fixes ran to 13:52. Task D's review of 39 certainty changes (q12, q13) and the settled-grade path were not in the estimate.

### 4. Planning Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: The order held: A first, so every later question was stored (q1 to q15, i1 to i4). The plan did not foresee that reviews would lower stored HIGH grades (q12), nor that 22 part groups would be taken as re-entries (q11).

### 5. Model Assignments

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Sonnet 5.5 readers and reviewers for the 60 papers, each checked with 0 problems; Sonnet subagents for F153's triage, controls right except 2 held controls that were real quote shortfalls. A fresh-eyes review found one latent vendor-rule gap (fixed in 65750a5).

### 6. Communication

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: One decision was asked in prose ("Tell me how to continue"); the team lead asked how it should be asked, and it went out as q14. i2 now blocks that shape, and a footer no longer hides a question. The team lead asked for no blank line after an item's title (75a671c).

### 7. Requirements Clarity

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: q12's "move them one level" was clear; q13 settled the one vendor-claim conflict. q10 corrected Sprint 18's reader prompt in 2,715 notes, 30 read rows and 28 review files.

### 8. Documentation

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Intake sections 82 to 84 record Tasks D, E and F, q10, q14 and the 4 partial reads. Every commit has a CHANGELOG entry; the guard caught two that were missing. F159 records that a paper's "Checked against source" line is a stale stored copy.

### 9. Process Issues

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Reader rule breaks recorded in section 82 (g919, g920, g161-r1, g276-r1, g235-r1, g730 and three blocked script attempts). The repository folder was unreachable for a short time on 2026-11-30 (cause not known); every tool call failed until it returned, and nothing was lost.

### 10. Risk Management

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Every store write (Task E's requotes, Task D's apply, q10, q14) had a verified backup first and a second run that found nothing. The applier refused twice before writing (an evidence tag it would have lost; a quote correction it would have made twice), as designed.

### 11. Next Sprint Readiness

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: F114 continues from the ranked list; F156 (Cyc resolvers), F157 (requote "held in part") and F159 (checked against source) are carded. Sprint 20's hand-over runs `scripts/validation_steps.py` first (i1).

### 12. Architecture Maintenance

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: No ADR amendment this sprint. The settled-grade path changes only a confirmed row's grade, from the stored row. F159 holds the ADR-0005 question on `checked_against_source`, a stored copy of what the reads compute.

### 13. Minor Function Updates for the Next Sprint Plan

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [Dev Team] Manual Validation steps stored and run before the hand-over -- target: Sprint 19 retrospective (i1, done), est: 60m. [Dev Team] A prose question, or one above the footer, blocked by the Stop hook -- target: Sprint 19 retrospective (i2, done), est: 30m.

### 14. Function Updates for the Future Backlog

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [Dev Team] F159, a paper's "Checked against source" agrees with its reads -- estimated: 90m, priority: 40, depends on: nothing.

### 15. Assigned Coding Agents Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Every reader and reviewer result passed the checker (60 of 60). Rule breaks were found and recorded, not trusted away; 4 QCi pages could not be read whole because their figures are remote images, and are stored as partial reads that name what was not seen.

### 16. Questions to be discussed before ending the sprint

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: None open: q1 to q15 are answered; i1 to i4 applied as recommended and reported in full.

## Improvement Decisions

Applied 2026-11-30 under the team lead's do-as-recommended rule (2026-11-22); each is stored in full in
`docs/sprints/SPRINT_19_DECISIONS.md` and reported in full, so one letter can reverse it. i1 is the team lead's own
item (2026-11-30: "Please suggest an improvement during retrospective").

| # | Title | Source | Type | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|---|
| i1 | Every Manual Validation step is run, and its output matched, before the hand-over | Team lead, categories 1 and 2 | Script + rule | 60m | Now (a): `scripts/validation_steps.py`, `docs/sprints/SPRINT_N_VALIDATION.json`, a Phase 5 line; Sprint 19's 4 steps pass |
| i2 | A question asked in prose, or above the status footer, is blocked | Dev Team, category 6 | Hook | 30m | Now (a): `block_procedural_question_stop.py`, tests proven red |
| i3 | No file changes while the commit gate runs | Dev Team, category 9 | Process | 0 | Skip, tracked (a): the guard catches it |
| i4 | "Checked against source" is a stored copy of what the reads say | Dev Team, categories 8 and 12 | Card | 10m | Backlog (a): F159, priority 40 |
