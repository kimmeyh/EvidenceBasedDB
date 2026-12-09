# Sprint 20 Retrospective: 60 Papers, Two Resolvers, a Current Check Date, Requotes, and a Meaning-Based Pair Screen

**Date**: 2026-12-08. **PR**: #199. Protocol: `docs/SPRINT_RETROSPECTIVE.md` (16 categories x 4 roles).
The team lead's feedback is recorded verbatim (combined Product Owner, Scrum Master and Lead Developer,
given as one line per category, and so repeated under each of the three roles). It opened with "Manual
Validation complete"; the four ADR amendments were approved the same day ("approve all four amendments as
written."). Counts are a snapshot as of the date each names.

## Sprint 20 Retrospective Feedback

### 1. Effective while as Efficient as Reasonably Possible

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: all five tasks (A to E) delivered. 61 F114 groups applied in two applies (48 on 2026-12-04, 13 after q10 to q13 on 2026-12-08); 459 F157 requotes plus 33 decided rows; two Cyc resolvers; the check date computed; F154 measured and closed. The waste, in order of cost: CI red on 7 pushes (94b38ea to 5f074b6), unseen until the hand-over; two gate failures from my own changes (the F167 card's Platform line; a Sprint 12 test that pinned a value q7 cut); two hook blocks for shell writes to code files.

### 2. Testing Approach

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every new guard proven red by injection, including the vendor-description path, the stored claim-type match, the decided-cut re-run and the two retrospective tests. One full suite before the hand-over (1,874 passed); `--changed` on every other commit; all 9 validation steps run and matched before the hand-over. The gap: CI was not read between pushes (i1, i2).

### 3. Effort Accuracy

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: the plan forecast about 687 minutes plus about 1,715 agent minutes of reading and about 190 of requoting. The work ran 2026-12-04 09:58 to 21:40 and 2026-12-08 about 18:00 to 20:37; the decisions q6 to q17 (12, after the plan's 5) were not in the estimate.

### 4. Planning Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: the order held (A's reads in the background while B, C and E ran). The plan did not foresee that 13 of 61 groups would need a team-lead grade (q10 to q13), nor that the requote batch would need q7, q8 and q14.

### 5. Model Assignments

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Sonnet 5.5 readers and reviewers for the 61 papers; Sonnet subagents for the requotes and the re-check. The q14 re-read ran with no hidden test items (17 items); every answer was checked by hand instead. The F146 audit called 12 of 38 hidden items "held" when they were not (F167 carded).

### 6. Communication

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every question stored in full first (q1 to q17). Two Evidence or Con lines held a wrong fact (q17: tests keep PDFs out of git; q12: no rule kept a vendor description MODERATE); each found after the answer and recorded in a "Changed since asked" line (i3).

### 7. Requirements Clarity

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: q10 ("regrade all of them MODERATE") and q6's question about order were clear; q16 needed no change.

### 8. Documentation

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: intake sections 85 to 88; ADR-0004 A11, ADR-0005 A12 to A14; every commit with a CHANGELOG entry; F165 to F167 carded.

### 9. Process Issues

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: CI unread for four days (i2); shell writes to test files blocked twice by the hook (the Edit tool was then used).

### 10. Risk Management

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: every store write after a verified backup, trial on a copy first; a second apply of each batch wrote nothing; the requote guard keeps 576 rows from older appliers.

### 11. Next Sprint Readiness

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: F165 (the reranker) and F166 (the map) sequenced by q15; F164, F167 carded; F114 has 1,190 papers left; F157 about 9 batches left.

### 12. Architecture Maintenance

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: the computed rule amended (A11, A12); the check date computed from the reads (A13); the vendor product-description rule now reachable from a review (`vendor_description`).

### 13. Minor Function Updates for the Next Sprint Plan

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: none beyond the cards.

### 14. Function Updates for the Future Backlog

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: F167 (the audit's wrong "held"), already carded.

### 15. Assigned Coding Agents Quality

- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: readers and reviewers good; one reader's cut added a guess ("probably meaning QP-QUBO") that the coordinator removed; the f114-calibrated quotes had to be taken from the raw text.

### 16. Questions to be discussed before ending the sprint

- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: none open; i1 to i3 applied as recommended.

## Improvement Decisions

Applied 2026-12-08 under the team lead's do-as-recommended rule (2026-11-22); each is stored in full in
`docs/sprints/SPRINT_20_DECISIONS.md` and reported in full, so one letter can reverse it.

| # | Title | Source | Type | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|---|
| i1 | A test finds a module CI does not install | Dev Team, categories 1, 2 and 9 | Test | 20m | Now (a): `tests/test_ci_dependencies.py`, proven red without numpy in ci.yml |
| i2 | Every gate's SUITE line names the branch's last CI result | Dev Team, categories 1 and 9 | Script + rule | 25m | Now (a): `scripts/run_suite.py` `ci_note`, test proven red; a line in the workflow |
| i3 | A fact in a question's Evidence or Con is checked before it is written | Dev Team, category 6 | Rule | 5m | Now (a): a line in `docs/SPRINT_RETROSPECTIVE.md` |
