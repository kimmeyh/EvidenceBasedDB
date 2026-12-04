# Sprint 20 Plan: 60 Papers, Two Resolvers, a Current Check Date, Requotes, and a Meaning-Based Pair Screen

**Dates**: from 2026-12-01. **Branch**: `feature/20261130_Sprint_20` (cut
at the Phase 6.6 carry-forward from Sprint 19's branch, 2026-11-30, after
PR #191 merged to develop and PR #198 to main; tagged `sprint-19`).
**Scope** (DEFINED, team lead, 2026-12-01, Phase 1.4): F114 at 60 papers,
F154, F157 (one batch), F156 and F159. q1 = a (F159 computes the line
from the newest coordinator read) and q2 = a (F162 carded, not in scope).
F160, F161, F162 and F39 were not selected, so model assignments rest on
`.claude/model_assignment_heuristics.json` (last changed 2026-11-07).

**Decisions**: `docs/sprints/SPRINT_20_DECISIONS.md`. q1 and q2 are
answered, and q3, q4 and q5 (2026-12-04, all as recommended); the tasks below are written for
each recommended option, and an answer that differs is absorbed in the
commit that records it.

**Approved**: team lead, 2026-12-04 ("plan approved"; "Sprint plan
approved as amended ... proceed with execution").

**Issues**: #200 (A), #201 (B), #202 (C), #203 (D), #204 (E), created
2026-12-04 at approval. **PR**: #199, draft.

## Objective

Read the next 60 papers on the one ranked list in full (F114). Show each
paper's real last check date (F159). Tie the two Cyc values to the
sources that compute them, so a changed source is found (F156). Requote one batch of the
"held in part" HIGH items (F157). Find out whether a meaning-based
screen finds the 24 known relations between papers before any map run
(F154).

## Tasks

Est is coordinator time for the judgment steps. Sprint 19's `## Actuals`:
tasks A to F estimated at about 554 minutes ran from 2026-11-25 01:15 to
2026-11-30 03:47 with a 3-day pause; Sprint 19 read 60 papers. Sprint
16's reads ran at 0.99 agent minutes per page; Sprint 15's review and
sign-off at 2.4 coordinator minutes per paper. Each task that changes
`store/`, `scripts/` or a hook carries one fresh-eyes review and fix
cycle. Runtime is separate, with its dominant term.

| # | Task | Est | Runtime (dominant term) | Owner |
|---|---|---|---|---|
| A | **F114, 60 papers from the one list.** (1) Step 1: `Papers\` checked for PDFs no record names (none new on 2026-12-01). Step 2: Christophe Pere's list checked (head 24853a7acb on 2026-12-01, the commit Sprint 19 recorded, so nothing new). The q7 step: papers intake entered at `seen` since Sprint 19 join the ledger (none on 2026-12-01). (2) q3 = a (answered 2026-12-04): the 8 QCi pages' images fetched once from QCi's public pages and saved in an `images\` folder beside each HTML outside the repository, with a list of each image's address, SHA-256 and date (INTAKE_WORKFLOW.md section 85); the 8 are read in full as the first 8. (3) The next 52 from `python scripts/reading_list.py`, in its order; a paper whose copy cannot be read is noted and the next is taken, until 60 are read. The selection saved in a `manifests/sprint20_reading_selection.json`. (4) Sprint 19's reader prompt plus the web-page image rule (team lead, 2026-12-04, with q3: every later web page is read with its images); `tests/test_reader_prompts.py` gains a check that every reader prompt from Sprint 20 on carries the rule, proven red on Sprint 19's prompt; up to 5 local readers; each reviewer reads the paper in full; one apply through `sync_decided_assertion`, verified backup first; a second apply writes nothing. (5) A 61st, F163, taken into this sprint by the team lead 2026-12-04: Javier Mancilla, "The bar for quantum credit models moved, and it is no longer XGBoost" (Quantum Fighter, Substack, published 2026-12-03, `https://quantumfighter.substack.com/p/the-bar-for-quantum-credit-models`). Not in the store before 2026-12-04; entered through intake as a web reference (F163's scope steps 1, 2 and 4; the UnderwriteBench leaderboard stays on F163's card), then read in full with its 3 images (saved 2026-12-04 in `D:\Data\Harold\EvidenceBasedDB\References\2026-12_Mancilla_The-bar-for-quantum-credit-models\`, with `images\IMAGES.txt`), in the same apply | 20m (selection) + 30m (QCi images) + 15m (image rule and its test) + 10m (the 61st's intake) + 147m (review and sign-off, 61 at 2.4m) + 15m (card snapshot) | the reads: 1,653 pages for the 52 `qml` papers (pdfinfo, 2026-12-01) plus the 8 QCi pages, about 1,700 agent minutes in the background at 0.99 per page (no reading budget), and about 15 more for the 61st (F163), about 1,715 in all. The readers are local Claude Code subagents on the team lead's plan (Sprint 16's rate was measured on them); no API spend, since Sprint 17's API credit is used up. The figure fetch: a few dozen requests, minutes | Claude, top tier (sign-off, certainty); Sonnet 5.5 readers and reviewers |
| B | **F159, the check date computed from the reads.** q1 = a: `scripts/view.py` and `store/export.py` show "Checked against source" from the paper's newest coordinator read; the stored field is labeled "at intake". A dated ADR-0005 amendment says the field is the intake date only and the shown date is computed. A test fails when the shown date differs from the newest coordinator read; proven red by injection. No store write | 90m | none | Claude, top tier |
| C | **F156, two Cyc resolvers.** q5 = a: two functions in `store/resolvers.py`, one reading the 13 `$list` constants from `inference_strategic_heuristics.java` (`GitHubRepos\larkc-cyc-engine-source`), one counting HLPredicate instances in `opencyc-latest.owl.gz` (moved from `work\f152\opencyc\` to `GitHubRepos\opencyc-owl\`, SHA-256 recorded). A table maps each assertion id to its resolver, its source file and the file's SHA-256 when computed (the amended rule, CLAUDE.md and ADR-0004 A11, 2026-12-04: the 2 values stay stored, with how they were computed). `view.py` shows the value as "computed from <file> on <date>"; `scripts/f146_checks.py` lists these ids as skipped with that reason. Tests: the source's SHA-256 is compared first, and the value is computed again only when it differs, then compared with the stored value; a changed constant or count in a copy of the source turns its test red | 120m | one parse of a 26 MB archive, about a minute | Claude, top tier |
| D | **F157, one requote batch.** The batch is 470 of the 4,672 "held in part" HIGH items (a tenth, as the card's "about 10 sprints" sizes it), drawn by `scripts/f153_triage.py source` with a fixed seed and controls. Each item read against its paper by Sonnet 5.5 subagents, in runs of 25; every proposed quote checked by `require_verbatim` before any write; a value that says more than its paper is cut to what the paper holds, or graded LOW with its reason, each such change named for sign-off. Written as `scripts/sprint19_f152_requotes.py` does, verified backup first; F146's audit run again on the batch | 60m (re-estimated from the card's 45m: about 10 overstatements to decide at Sprint 19's 2%) | about 19 subagent runs of 25 items, about 10 minutes each | Claude, top tier (sign-off); Sonnet 5.5 subagents |
| E | **F154, a meaning-based pair screen.** q4 = a: a 5-minute spike first (fastembed with `BAAI/bge-small-en-v1.5` in `D:\Data\Harold\EvidenceBasedDB\work\f154\venv`, 100 assertions embedded). Then every assertion embedded; for each assertion the nearest assertions from other papers listed; recall measured on the 24 known relations (`f146_checks.py known_pairs`) at several cut-offs, and precision sampled. The map runs only if recall is useful; an upgrade under the q12 rule needs a dated ADR-0004 amendment before any write. If the spike fails, the task stops and reports, and the plan asks again | 180m [no-history] timebox | the embedding of 43,404 assertions, minutes on the CPU; a map run, if any, subagent minutes sized after the recall | Claude, top tier |

**Sequence**: A's selection and the QCi figures first, so its readers
start at once and run in the background, up to 5 at a time. B, C, D and
E are worked while they read, in that order. One apply at a time: D's
when it is ready, then A's.

**Total**: about 687 minutes at the estimates (659 at drafting; plus
15m on 2026-12-04 for the web-page image rule and its test, with q3, and
13m for the team lead's 61st paper, about 4,000 words and 3 images), plus about 1,715 agent
minutes of reading and about 190 subagent minutes of requoting in the
background (a usage-limit pause is waited out, never cut around). No
findings allowance: verification does not dominate the scope.

**If a Criterion 3 stop becomes necessary, the cut line is E, then D**:
each moves to the backlog. Deferring approved work is a Class 3 decision
and is never made unilaterally.

**Full suite**: once, before the Manual Validation hand-over (F150).
Every other gate is `python scripts/run_suite.py --changed`.

## Pre-flights performed at planning (SPRINT_PLANNING.md, capability pre-flight)

- **Phase 2 gates** (2026-12-01): PR #191 merged to develop (28ecb51)
  and PR #198 to main (72fdedf, tagged `sprint-19`); no open sprint
  issue; the working tree clean except `.vscode/`. Dependency check:
  `uv pip list --outdated` lists the global Python environment's packages
  only (among them `anthropic` 2.6.0, latest 2.16.0); no Sprint 20 task
  uses them, and no security advisory is named here. The gate on the
  refinement commit (ed4d92c): `run_suite.py --changed`, 636 passed.
- **The reading list** (snapshot as of 2026-12-01): 1,250 papers not
  read in full. The top 8 are QCi pages read in part (q3). The next 60
  are `qml` papers read in part, all with a local PDF, 1,918 pages
  (pdfinfo). With q3 = a, the 52 taken (list places 9 to 60) hold 1,653
  pages.
- **Step 1 and step 2**: `Papers\` holds 414 PDFs; 145 are named by no
  record's `access`, all ledger downloads; none saved since 2026-11-24.
  Christophe Pere's list head is 24853a7acb (2026-11-23), the commit
  Sprint 19 recorded.
- **New `seen` papers** (q7): the 190 `seen` records outside the ledger
  are 173 GitHub repositories (F162), 6 withdrawn and 2 retracted papers,
  2 books (F138) and F90's 7. None is new.
- **F159**: `paper_fields.checked_against_source` and `paper_reads` exist;
  `view.py paper` lists the reads since Sprint 19's q15 (19f0810).
- **F156**: the Java file is in `larkc-cyc-engine-source`
  (`cycl\inference\harness\`); the OWL archive is only in
  `work\f152\opencyc\` (26,097,742 bytes, 2026-11-25). The local clone
  `D:\Data\Harold\github\opencycasanchez75` does not hold it.
  `store/resolvers.py` holds resolvers as functions; the schema has no
  resolver field (q5).
- **F157**: `scripts/f153_triage.py` has the source pass (`source`,
  `check-source`, `report-source`); Sprint 19 ran it on 100 items in 4
  runs (intake section 84).
- **F154**: no embedding library in `C:\python312` and no embedding model
  in the local cache (q4). GPU: RTX 4070 laptop, 8 GB.
- **Plan-to-branch verification** (3.2.2.1): no Task A to E artifact
  exists (no Sprint 20 selection manifest; no computed check date in
  `view.py`; no Cyc resolver in `store/resolvers.py`; no Sprint 20 requote
  manifest; no `work\f154\`). F114, F154, F156, F157 and F159 are open
  cards.

## Decisions for the team lead

Stored in full in `docs/sprints/SPRINT_20_DECISIONS.md`; each answer is
recorded there, verbatim, dated from the clock.

- q1. How a paper's "Checked against source" line is kept current
  (F159): answered "q1. a" (2026-12-01).
- q2. What happens to the 173 GitHub repository records still at "seen":
  answered "q2. a" (2026-12-01).
- q3. The 8 QCi web pages at the top of the reading list: answered
  "q3. a" (2026-12-04), with the standing rule that every web page is read
  with its images.
- q4. How F154's semantic screen gets its embeddings: re-asked
  2026-12-04 with the team lead's question answered and an option d;
  answered "q4 a" (2026-12-04).
- q5. Where F156's resolvers are recorded: re-asked 2026-12-04 after the
  "computed, never stored" rule was amended (ADR-0004 A11); answered
  "q5. a" (2026-12-04).

## Premise falsifier

**The premises**: (a) at least 60 of the list's top papers can be read
in full (A); (b) the newest coordinator read is a paper's real last
check (B); (c) both Cyc values can be computed from local files (C); (d)
most "held in part" items need only longer quotes, as Sprint 19's sample
found (D); (e) a meaning-based screen finds relations the word-overlap
screen missed (E).

**What would disprove each**: (a) a QCi figure cannot be fetched, or a
PDF has no text: A notes it and takes the next paper; (b) a paper with a
coordinator read whose stored date is newer than every read: B's test
lists it; (c) the Java constants or the HLPredicate count differ from the
stored values: C's test fails, and the stored value is the one in
question; (d) more than 10% of the batch says more than its paper: D
reports the rate and stops before the apply; (e) recall on the 24 stays
near 0 at every cut-off: E reports it and no map runs.

**The checks cannot merely confirm**: B's and C's tests are proven red by
injection; D's controls carry known answers; E's recall is measured on
relations judged before the screen existed.

## Risks

| Risk | Mitigation |
|---|---|
| A fetched figure is the wrong image | Each image is saved under the name its HTML gives and checked against the page before the read |
| 60 papers outrun the usage limits | Up to 5 readers; a pause is waited out, never cut around; progress files restart a reader where it stopped |
| An apply writes an undecided field | `sync_decided_assertion` only; a verified backup first; a second apply writes nothing |
| F159 hides the intake date | The stored field stays and is shown, labeled "at intake" |
| A resolver reads a moved or changed file | The OWL archive's SHA-256 is recorded; a missing file raises, never a remembered value |
| A requote says more than its paper | `require_verbatim` before any write; each overstatement named for sign-off |
| The embedding install changes the global Python | A separate virtual environment outside the repository (q4 = a) |
| F154 changes a grade | No grade changes without the ADR-0004 amendment first |
| An agent writes a result by script or by edit | The i1 sentence in every prompt; `tests/test_reader_prompts.py` |
| A write reaches a sibling repository | Phase 2 read only; no fetch in a sibling repository |
| Session continuity | `sprint_status.json` note at every task start, with the clock time; readers' progress files |

## Definition of Done

- A: 60 papers read in full, reviewed and applied once, each skipped paper noted with its reason; the 8 QCi pages read with their figures; the selection manifest; F114's card snapshot; a second apply writes nothing
- B: the computed line in the view and the export; the ADR-0005 amendment; the test proven red
- C: both resolvers and their table; both tests proven red; the archive's SHA-256 recorded; F146's audit skips the 2 ids
- D: 470 items decided and written, backup first; a second apply writes nothing; the audit re-run gives "held" for every requoted item; the count left recorded with its date
- E: the spike's result; recall on the 24 at each cut-off and the chosen setting; precision sampled; any map run checked by `f146_checks.py`
- CI green on the sprint PR before Manual Validation

## Out of scope

F160 (papers with no citation count), F161 (Sprints 9 to 11's
theoretical results), F162 (the GitHub repository records) and F39 (not
selected). F138 and F90 (HOLD). Any requote beyond D's batch. Any grade
change from F154 before its ADR-0004 amendment. Any write to
`hsbc-qfraud-phase2`, `hsbc-quantum-fraud-2026` or `spamfilter-multi`.
