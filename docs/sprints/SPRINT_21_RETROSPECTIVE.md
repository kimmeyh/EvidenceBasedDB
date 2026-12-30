# Sprint 21 Retrospective: 60 Papers, Citation Counts, a Fixed Quote Audit, a Second Requote Batch, a Reranked Pair Screen, and Python 3.14

**Date**: 2026-12-26. **PR**: #206. Protocol: `docs/SPRINT_RETROSPECTIVE.md` (16 categories x 4 roles).
The team lead's feedback is recorded verbatim (combined Product Owner, Scrum Master and Lead Developer,
given as one line per category, and so repeated under each of the three roles). Manual Validation was
answered 2026-12-14 (q4 to q14). Counts are a snapshot as of the date each names.

## Sprint 21 Retrospective Feedback

### 1. Effective while as Efficient as Reasonably Possible

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: all six tasks (A to F) delivered between the plan's approval (2026-12-12 21:39) and the hand-over (2026-12-13 08:19). 60 papers read in full and applied (4,122 new assertions); F167's audit fixed (wrong "held" 34 of 99 to 4 of 59); 462 requotes; the rerank measured; Python 3.14 in uv-made venvs. The waste, in order of cost: 10 Manual Validation steps that were my own spot-checks (i2); a CI failure on 3b4a8f5 that the gate passed (i1); the Manual Validation regrade needed a one-off script (i3) and 7 reviews finalized twice, once for a doubled phrase in their reason.

### 2. Testing Approach

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every new guard proven red by injection, including the hook fallback, the 3.14 interpreter test, the quoted-title exemption and both retrospective tests. One full suite under 3.14 before the hand-over (1,902 passed); `--changed` on every other commit. The fresh-eyes review of Task F caught a real defect at the task's commit: `|| exit 2` would lock every tool when the venv is missing (fixed in 0235b2f). The gap: the CHANGELOG date guard measured against the previous commit, not the one being made (i1).

### 3. Effort Accuracy

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: the plan forecast about 984 coordinator minutes plus about 2,000 agent minutes in the background. Tasks A to F ran in about 640 wall-clock minutes (2026-12-12 21:39 to 2026-12-13 08:19), the reads and runs in parallel. A (25m forecast) took 3m; F (300m) took about 45m including the review fix. The 14 decisions and their applies after the hand-over were not in the estimate.

### 4. Planning Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: the order held: B's reads in the background while C, D and E ran, F last after every store write, so no apply ran across the Python switch. q3's measured choice of MiniLM at planning saved E a second model. The plan did not foresee 11 decisions from the reviews and the requote batch (q4 to q14).

### 5. Model Assignments

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Sonnet 5.5 readers and reviewers for the 60 papers; Sonnet subagents for the audit, the requotes and the map runs; one fresh-eyes reviewer for Task F, which found the defect named in category 2. The coordinator kept the sign-off and every certainty change.

### 6. Communication

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every question stored in full first (q1 to q14, i1 to i3). The hand-over listed 10 view.py looks as Manual Validation steps; the team lead answered "These are not 'Manual Validation Steps'" (i2). The papers the team lead named on 2026-12-15 were each resolved to a source before they were carded, with 3 inferred identities marked.

### 7. Requirements Clarity

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: q2 changed from a to c (venv), then "uv with venv"; both were applied before the plan was approved. The five standing permissions (q4, q5, q7, q10, q11) state their scope in one sentence each.

### 8. Documentation

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: intake sections 89 to 93; F169 and F170 carded, F168 withdrawn with its number not reused; every commit with a CHANGELOG entry. No ADR changed this sprint.

### 9. Process Issues

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: a gate started with a shell `&` stopped when its call ended and wrote nothing; the Bash tool's background run worked. `f117_review.py finalize` refuses a group already applied, so q9's re-finalize needed `--store` with a copy of the pre-apply backup. The US English guard refused a quoted paper title; fixed at the team lead's request (546fba9).

### 10. Risk Management

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every store write after a verified backup; a second apply wrote nothing; the old escalation decisions kept in `escalations_before_s21mv\` before q9 and q11 changed them. The Python switch ran last, with 3.12 kept as the fallback.

### 11. Next Sprint Readiness

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: F169 (the 10 papers the q9 proofs take a step from) and F170 (20 new papers, g738, 3 other sources) at Priority 10; F166's threshold now has a forecast from F165; F157 has about 3,700 items left; F114 lists 1,134 papers.

### 12. Architecture Maintenance

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: no ADR changed against origin/develop. The rerank's vectors and scores kept with their resolver, source, fingerprint and date (ADR-0004 A11). Every environment now made and filled by uv.

### 13. Minor Function Updates for the Next Sprint Plan

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: none beyond the cards.

### 14. Function Updates for the Future Backlog

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: F171 (one tool for a team lead's regrade), from i3.

### 15. Assigned Coding Agents Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: readers and reviewers good; reviewers escalated 18 HIGHs (q9, q11) for the right reason, each checked by the coordinator. The audit subagents on the new prompt called 4 of 59 wrongly "held", against 34 of 99 on the old one.

### 16. Questions to be discussed before ending the sprint

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: none open; i1 to i3 applied as recommended, then answered 2026-12-27 (i1 = c, skipped and tracked; i2 = a; i3 = a).

## Improvement Decisions

Applied 2026-12-26 under the team lead's do-as-recommended rule (2026-11-22); each is stored in full in
`docs/sprints/SPRINT_21_DECISIONS.md` and reported in full, so one letter can reverse it. The team lead answered
2026-12-27: "i1. c i2. a i3. a". i1 was taken out (the test restored) and is tracked.

| # | Title | Source | Type | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|---|
| i1 | The CHANGELOG date guard also measures against today, at the desk | Dev Team, categories 1 and 2 | Test | 15m | Skip, track (c), team lead 2026-12-27; the e12fc96 change taken out |
| i2 | The validation-step runner refuses a spot-check, a test run or a dry run | Dev Team, categories 1 and 6 | Script + test | 25m | Now (a): `own_check` in `scripts/validation_steps.py`, proven red; the docstring example changed |
| i3 | One tool for a team lead's regrade at Manual Validation | Dev Team, categories 1 and 14 | Card | 5m | Backlog (a): F171, Priority 40 |
