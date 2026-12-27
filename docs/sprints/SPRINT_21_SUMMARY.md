# Sprint 21 Summary: 60 Papers, Citation Counts, a Fixed Quote Audit, a Second Requote Batch, a Reranked Pair Screen, and Python 3.14

**Dates**: 2026-12-09 to 2026-12-26. **Branch**: `feature/20261209_Sprint_21`.
**PR**: #206 into develop. **Issues**: #207 to #212 (Tasks A to F).
Sources: the plan (`SPRINT_21_PLAN.md`), the decisions (`SPRINT_21_DECISIONS.md`), `git log`, the issues, the
retrospective (`SPRINT_21_RETROSPECTIVE.md`), `.claude/sprint_status.json`, and intake sections 89 to 93
(`docs/INTAKE_WORKFLOW.md`). Every count below is a snapshot as of the date it names.

## What shipped

- **F160 (Task A, #207).** 6 papers given a citation count and an abstract from OpenAlex, saved in
  `manifests/sprint19_reading_ranking.json` with source and date; 15 left.
- **F114 (Task B, #208).** 60 papers read in full: Christophe Pere's 4 new list papers, entered first, and 56 from
  the one list. One apply (2026-12-13): 4,122 new assertions (1,399 HIGH, 2,723 LOW); 23 certainty changes applied
  as recommended. Section 89.
- **F167 (Task C, #209).** The Sprint 18 audit's wrong "held" measured: 34 of 99 (26% to 44%), about 2,015 to 3,456
  of its 7,832 "held" items in doubt. A new prompt that names a quote for each part of a value: 4 of 59 (3% to 16%).
  Section 90.
- **F157 (Task D, #210).** Requote batch 2: 470 drawn, 462 requoted; 394 of 462 held on the new prompt's re-check
  (85.3%). The 68 "held in part" stay as they are (q8 = c). Section 91.
- **F165 (Task E, #211).** A cross-encoder rerank of each assertion's nearest 20 (822,229 pairs, 118 minutes). It
  does not lift the known relations (top 1 finds 4 of 24); at a score of 4 or more, 97 of 300 judged related. F166's
  cost forecast at two thresholds. Section 92.
- **F164 (Task F, #212).** Python 3.14 in venvs made and filled by uv (`.venv`, `ocr-venv`, the F154 venv); the 14
  hooks run on the venv and fall back to the global python only when it is missing; CI on setup-uv. Full suite under
  3.14: 1,902 passed.
- **After the hand-over.** q4 to q14 applied (q9 = c: 7 HIGHs kept; q11 = b: 11 set MODERATE; F168 withdrawn; F169
  carded). F170 carded: the papers and sources the team lead named on 2026-12-15. A quoted paper title keeps its
  exact spelling under the US English guard.

## Decisions

- Plan: q1 (2026-12-10) a; q2 c with uv in every venv, q3 MiniLM by measured quality and value (2026-12-12); approved
  2026-12-12 21:39.
- Manual Validation (2026-12-14): q4, q5, q6, q7, q10, q12, q13 = a; q8 = c; q9 = c ("target the unread papers for the
  next sprint"); q11 = b; q14 = c. Standing permission for q4, q5, q7, q10 and q11: "you can make these changes per
  your recommendation without consulting me in the future". The 10 view.py steps were accepted as Claude's checks:
  "These are not 'Manual Validation Steps'."
- Retrospective (2026-12-26): "Very Good" in every rated category; "none" for minor updates, backlog updates and
  open questions. i1 to i3 applied as recommended, then answered 2026-12-27 ("i1. c i2. a i3. a"): i1 (the
  CHANGELOG guard measures against today at the desk) taken out and tracked; i2 (the validation runner refuses
  spot-checks, test runs and dry runs) and i3 (F171 carded) kept.

Store (2026-12-26): 53,941 records, 51,562 assertions (15,754 HIGH, 150 MODERATE, 35,655 LOW, 1 VERY LOW, 2
ungraded); 2,379 papers (read 1,859). At the end of Sprint 20 (2026-12-08): 47,440 assertions, 14,365 HIGH.

## Actuals

Wall clock from `git log` and the status notes (local time). Plan estimate: about 984 minutes, plus about 1,700
agent minutes of reading, about 270 of audit and requote runs and about 30 of map runs in the background.

- Phase 1 to 3: 2026-12-09 09:30 to 2026-12-11 17:27 (plan drafted, draft PR #206); approved 2026-12-12 21:39.
- Task A: 21:39 to 21:42 (forecast 25m).
- Task B: setup 21:57; reads in the background; applied 2026-12-13 07:29 (forecast 209m of coordinator time).
- Task C: 21:57 to 22:25 (forecast 120m).
- Task D: setup 22:48; done 2026-12-13 03:01 (forecast 90m).
- Task E: 03:01 to 06:58, including the 118-minute rerank (forecast 240m).
- Task F: 07:29 to 08:14, including the review fix (forecast 300m).
- Hand-over: 2026-12-13 08:19, after one full suite. Manual Validation answers applied 2026-12-14 00:28.
- Not estimated: the 11 decisions after the plan (q4 to q14) and their applies.

## Findings surfaced

- The hand-over's 10 steps were Claude's own spot-checks, a shape copied from the runner's own example through
  Sprints 19 to 21 (i2).
- The CHANGELOG guard passed at the desk and failed on CI, because the gate runs before the commit it guards (i1).
- Each Manual Validation regrade of rows the apply does not rewrite needs a one-off script (three in three sprints;
  i3, F171).
- 7 stored HIGHs rest on a step their paper takes from another paper; the 10 papers are F169.
- The Sprint 18 audit called about one in three part-held values "held"; the stored "held" items it put in doubt are
  counted in section 90.
