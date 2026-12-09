# Sprint 20 Summary: 60 Papers, Two Resolvers, a Current Check Date, Requotes, and a Meaning-Based Pair Screen

**Dates**: 2026-12-01 to 2026-12-08. **Branch**: `feature/20261130_Sprint_20`.
**PR**: #199 into develop. **Issues**: #200 to #204 (Tasks A to E).
Sources: the plan (`SPRINT_20_PLAN.md`), the decisions (`SPRINT_20_DECISIONS.md`), `git log`, the issues, the
retrospective (`SPRINT_20_RETROSPECTIVE.md`), `.claude/sprint_status.json`, and intake sections 85 to 88
(`docs/INTAKE_WORKFLOW.md`). Every count below is a snapshot as of the date it names.

## What shipped

- **F114 (Task A, #200).** 61 papers read in full: the 8 QCi pages with their captured images (section 85), the
  next 52 from the one list, and F163 (Mancilla's post). Applied in two applies: the 48 groups that needed no
  decision (2026-12-04), and the 13 the team lead decided in q10 to q13 (2026-12-08). A second apply of each wrote
  nothing. Section 86.
- **F159 (Task B, #201).** A paper's "Checked against source" date is computed from its newest coordinator read on
  each view; the stored field is shown as "Checked when first read" (ADR-0005 A13).
- **F156 (Task C, #202).** Two Cyc resolvers; their values stored with the resolver, the source, its SHA-256 and the
  date (ADR-0004 A11, ADR-0005 A12).
- **F157 (Task D, #203).** One requote batch: 470 drawn, 459 requoted and applied, 442 of 459 held on F146's re-check;
  then q7, q8 and q14: 33 more rows (25 requoted, 8 cut to what their papers hold), 30 of them held on re-check.
  Section 87.
- **F154 (Task E, #204).** A meaning-based pair screen measured (5 of 24 known relations at each assertion's nearest
  neighbor from another paper, 12 of 24 in its nearest 50; Sprint 18's word-overlap screen found 0) and closed (q6 = b); F165 (a reranker) and F166 (the map) carded and ordered (q15 = a). Section 88.
- **Process.** The "computed" rule amended: a computed fact may be stored with how it was computed (CLAUDE.md,
  ADR-0004 A11, ADR-0005 A12). The repository recorded as public (ADR-0005 A14, q17 = a). CI installs numpy (it was
  red on 7 pushes). F164, F165, F166 and F167 carded.

## Decisions

- Plan: q1 to q5 (2026-12-04), all a; approved as amended.
- During execution: q6 to q14 (2026-12-08). q10: the stored HIGH rows lowered to MODERATE; q11: one value split into
  a HIGH scope and a LOW claim; q12 = b: a vendor's product description stays MODERATE under the store's rule; q13: the
  Killoran construction stays HIGH; q7, q8 and q14: the requote rows decided.
- q15 to q17 (2026-12-08): F165 before F166; no ruleset change (q16); the repository is public (q17 = a).
- Manual Validation (handed over 2026-12-08 20:39): the four ADR amendments approved as written; Manual Validation
  complete 2026-12-08.
- Retrospective (2026-12-08): "Very Good" in every rated category; "none" for minor updates, backlog updates and
  open questions. i1 (a test for modules CI does not install), i2 (the SUITE line names the last CI result) and i3
  (a fact in an Evidence or Con line is checked first) applied as recommended.

Store (2026-12-08): 49,815 records, 47,440 assertions (14,365 HIGH, 139 MODERATE, 32,933 LOW, 1 VERY LOW, 2
ungraded); 2,375 papers (read 1,855). At the end of Sprint 19 (2026-11-30): 43,404 assertions, 13,412 HIGH.

## Actuals

Wall clock from `git log` and the status notes (local time). Plan estimate: about 687 minutes, plus about 1,715
agent minutes of reading and about 190 of requoting in the background.

- Phase 1 to 3: 2026-12-01 10:35 to 23:57 (plan drafted); approved 2026-12-04 11:17.
- Tasks A to E: 2026-12-04 12:30 to 21:40 (A's first apply, B, C, D's batch, E).
- Decisions q6 to q17 and their applies: 2026-12-08 to 20:20; the hand-over 20:39 after one full suite (1,874 passed).
- Not estimated: the 12 decisions after the plan, and their applies.

## Findings surfaced

- CI was red on 7 pushes (94b38ea to 5f074b6) and nothing local read it; found at the hand-over (i1, i2).
- Reviews found 13 of 61 groups needing a team-lead grade; a vendor's product description had no path from a review
  to the store's MODERATE rule until `vendor_description` (q12).
- F146's audit calls some items "held" that are not (12 of 38 hidden items): F167.
- 3 re-checked rows rest on symbols the PDF text layer drops; quotes cannot fix them (F157's card).
- Two question entries held a wrong fact, found after the answer (q12's Con, q17's Evidence): i3.
