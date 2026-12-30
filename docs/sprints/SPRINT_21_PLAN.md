# Sprint 21 Plan: 60 Papers, Citation Counts, a Fixed Quote Audit, a Second Requote Batch, a Reranked Pair Screen, and Python 3.14

**Dates**: from 2026-12-11. **Branch**: `feature/20261209_Sprint_21` (cut
at the Phase 6.6 carry-forward from Sprint 20's branch, 2026-12-09, after
PR #199 merged to develop and PR #205 to main; tagged `sprint-20`).
**Scope** (DEFINED, team lead, 2026-12-11, Phase 1.4): F114 at 60 papers,
F160 (one share), F157 (one requote batch), F165, F167 and F164. q1 = a
(2026-12-10): F163 closed, the UnderwriteBench leaderboard not entered.
F166, F161, F162 and F39 were not selected, so model assignments rest on
`.claude/model_assignment_heuristics.json` (last changed 2026-11-07).

**Decisions**: `docs/sprints/SPRINT_21_DECISIONS.md`. q1, q2 and q3 are answered:
q3 (2026-12-12: measured, MiniLM picked) and q2 = c (2026-12-12, changed
from a: a 3.14 virtual environment for this repository). Each answer is
absorbed in the tasks below.

**Approved**: team lead, 2026-12-12 ("Sprint plan approved as amended (with any comments I provided), proceed with
execution"), with q2 = c and the uv change below.

**uv with a venv** (team lead, 2026-12-12: "we should be using uv with venv for python packages"; "Can we change it
to use uv with venv in this sprint along with the python 3.14 change"): until now the global 3.12 packages were
installed with `uv pip install --system`, and `ocr-venv` and the F154 venv were made with `python -m venv`. Task F
moves all three environments to uv-built 3.14 venvs.

**Issues**: #207 (A), #208 (B), #209 (C), #210 (D), #211 (E), #212 (F), created
2026-12-12 at approval. **PR**: #206, draft.

## Objective

Read the next 60 papers on the one ranked list in full (F114). Give a
citation count to a quarter of the papers that have none, so they rank
by relevance (F160). Measure and fix the quote audit's wrong "held"
(F167), then requote a second batch with the fixed audit (F157). Find out
whether a local reranker lifts the 24 known relations to the top of each
assertion's neighbors (F165). Move this repository to Python 3.14, proven
by the sprint's one full suite (F164).

## Tasks

Est is coordinator time for the judgment steps. Sprint 20's `## Actuals`:
about 687 minutes estimated; tasks A to E ran 2026-12-04 12:30 to 21:40,
and 12 decisions after the plan (q6 to q17, not estimated) ran to
2026-12-08 20:20. Sprint 16's reads ran at 0.99 agent minutes per page;
Sprint 15's review and sign-off at 2.4 coordinator minutes per paper.
Each task that changes `store/`, `scripts/` or a hook carries one
fresh-eyes review and fix cycle. Runtime is separate, with its dominant
term.

| # | Task | Est | Runtime (dominant term) | Owner |
|---|---|---|---|---|
| A | **F160, one share of the papers with no citation count.** 21 papers on the list have no count (2026-12-11). The share is 6 of them, the first 6 in `reading_list.py` order: each abstract read from the local copy or the landing page (read only); the count from a named source, or a recorded reason none exists; both saved in `manifests/sprint19_reading_ranking.json` with the source and date, never in the store. Done before A's selection, so the 60 are taken from the updated order | 25m | a few page reads, minutes | Claude, top tier |
| B | **F114, 60 papers.** (1) Step 1: `Papers\` holds no PDF saved after 2026-12-01 (checked 2026-12-11). Step 2: Christophe Pere's list head is bc7e127e19 (2026-12-07); its 4 new papers (arXiv 2612.01736, 2612.02404, 2612.06245, 2612.07237) are fetched from arXiv once, entered through intake, and count inside the 60. The q7 step: papers entered at `seen` since Sprint 20 join the ledger. (2) The other 56 from `python scripts/reading_list.py`, in its order after A; a paper whose copy cannot be read is noted and the next is taken. Places 1 to 56 on 2026-12-11 hold 54 PDFs (1,560 pages, pdfinfo) and 2 web pages: g853 (QCi; its images were saved in Sprint 20) and Dunjko's Quantum Views page (12 images, fetched once and saved beside it with their addresses, SHA-256 and date, INTAKE_WORKFLOW.md section 85). The selection saved in `manifests/sprint21_reading_selection.json`. (3) Sprint 20's reader prompt with the web-page image rule; up to 5 local readers; each reviewer reads the paper in full; one apply through `sync_decided_assertion`, verified backup first; a second apply writes nothing. (4) F114's card snapshot | 20m (selection) + 20m (4 new papers' intake) + 10m (Dunjko's images) + 144m (review and sign-off, 60 at 2.4m) + 15m (snapshot) = 209m | the reads: about 1,560 pages plus the 4 new papers and 2 web pages, about 1,700 agent minutes in the background at 0.99 per page (no reading budget). Local Claude Code subagents; no API spend | Claude, top tier (sign-off, certainty); Sonnet 5.5 readers and reviewers |
| C | **F167, the audit's wrong "held".** (1) About 100 items F146's audit called "held", drawn with a fixed seed across the audit's runs; each read against its paper as F157 reads, in runs of 25 with controls. (2) The wrong-"held" rate with its 95% interval. (3) The wrong ones read for a shared cause; `manifests/sprint18_f146/AUDIT_PROMPT.md` changed (for example, name the quote that holds each part of the value); a test in `tests/test_reader_prompts.py`'s pattern, proven red on the old prompt. (4) The same 100 audited again with the new prompt; the rate after, with its interval. (5) The count of stored "held" items the rate puts in doubt, recorded with its date. No store write | 120m | about 8 subagent runs of 25 items (4 reads, 4 re-audits), about 10 minutes each | Claude, top tier; Sonnet 5.5 subagents |
| D | **F157, requote batch 2.** About 470 of the remaining "held in part" HIGH items, drawn by `scripts/sprint20_f157_requotes.py` with a new seed, batch 1's items left out (a batch parameter added; Sprint 20's batch draws the same items as before, tested). Each item read against its paper by Sonnet 5.5 subagents in runs of 25 with controls; every proposed quote checked by `require_verbatim` before any write; a value that says more than its paper cut to what the paper holds, or graded LOW with its reason, each named for sign-off. Verified backup first; the re-check uses C's fixed audit prompt | 90m (re-estimated from the card's 45m: Sprint 20's batch needed q7, q8 and q14) | about 19 subagent runs of 25 items, about 10 minutes each, about 190 subagent minutes | Claude, top tier (sign-off); Sonnet 5.5 subagents |
| E | **F165, rerank the nearest 20.** q3 (2026-12-12, measured at planning: MiniLM picked on quality and value): the vectors computed again (`sprint20_f154_screen.py embed`; the Sprint 20 apply made them stale), the nearest 20 listed again; `Xenova/ms-marco-MiniLM-L-6-v2` scores all of them (about 752,010 pairs); no second model (q3's comparison was done at planning). Recall on the 24 at the reranked top 1, 2, 3 and 5 and at score thresholds; a judged sample of about 300 pairs in 3 map runs with controls, for precision; both with 95% intervals. A forecast for F166 (pairs, runs, subagent hours) at the proposed threshold. The vectors and scores kept with their resolver, source, fingerprint and date (ADR-0004 A11). The run writes heartbeat progress to a file. No store write | 240m | the MiniLM run, about 1.8 to 2.0 hours of CPU at 103 to 114 pairs a second (Sprint 20 spike; q3's measure); the embedding of about 47,440 assertions, minutes; 3 map runs, about 30 subagent minutes | Claude, top tier; Sonnet 5.5 map runs |
| F | **F164, Python 3.14.** q2 = c. (1) Inventory: every module-level and function-level import in `scripts/`, `store/`, `tests/` and `.claude/hooks/` mapped to its package (pytest, pytest-xdist, numpy, defusedxml, anthropic, python-dotenv; fastembed in the F154 venv; rapidocr and onnxruntime in `ocr-venv`); each package's 3.14 wheel checked on PyPI or its release notes, with the date. (2) The Python 3.13 and 3.14 "What's New" removals and deprecations read; the code searched for each one. (3) Every environment made and filled by uv, never pip or `--system`: a 3.14 virtual environment at `D:\Data\Harold\github\EvidenceBasedDB\.venv` (already ignored by git) made with `uv venv --python 3.14` and filled with `uv pip install -r <requirements> --python .venv\Scripts\python.exe`, versions pinned; `ocr-venv` and the F154 venv rebuilt the same way on 3.14; the global 3.12 and `C:\Python314` left as they are. A test fails on a documented install command that uses pip or `--system`, proven red. (4) The 14 hook commands and the 43 documented commands changed to `.venv\Scripts\python.exe`; CI's `python-version` set to 3.14 and CI makes its own `.venv` with uv from the same requirements files; a test fails on a hook or documented command with bare `python`, proven red. (5) Each hook proven to fire under 3.14 (one injected block each); `ocr-venv` and the F154 venv rebuilt on 3.14 and their tests run; one dry run of each write-shaped script. (6) The sprint's one full suite runs under 3.14. 3.12 stays installed as the fallback. Every package version changed listed in the CHANGELOG with its reason. Done last, after every store write, so no apply runs across the switch | 300m [no-history] (the card's 240m plus 45m for q2 = c and 15m for uv in every environment) timebox | the full suite under 3.14 once; three venv builds, minutes | Claude, top tier |

**Changes since approval** (each also in `sprint_status.json` and INTAKE_WORKFLOW.md section 89):

- B, 2026-12-12: g853 (the QCi space-logistics page) is skipped again with Sprint 20's reason (its page is the site's
  menus; its one document is a version of a paper read in full), not read as places 1 to 56 implied.
- B, 2026-12-12: perlin-2021, pelofske-2023 and herbert-2022 are skipped, not read again as the pre-flight said: each
  has a reader file from F144's Batch API reads that is written and not applied, and the selection rule Sprint 20 used
  skips such a paper. The 56 are list places 6 to 63.
- B, 2026-12-12: Dunjko's 12 page images are all site logos and share icons, none part of the article, so none was
  fetched and no bundle was built; the 10m for them is returned.
- C, 2026-12-12: the audit prompt is not edited in place. A new prompt, `manifests/sprint21_f167/AUDIT_PROMPT.md`,
  is written beside Sprint 18's, which stays as it ran. "Before" is the old prompt run again on the same items, the
  same day, beside the new one, so a lower rate cannot come only from drawing items the old audit called "held"
  (about 4 more subagent runs).

**Sequence**: A first (25m), so B's selection uses the updated order.
B's selection and intake next, so its readers start and run in the
background, up to 5 at a time. C, then D (its re-check uses C's fixed
prompt), then E, worked while the readers read; E's 2-hour CPU run in
the background beside them. One apply at a time: D's when it is ready,
then B's. F last, after every store write; its full suite under 3.14 is
the sprint's one full suite before the Manual Validation hand-over.

**Total**: about 984 minutes at the estimates (A 25, B 209, C 120, D
90, E 240, F 300), plus about 1,700 agent minutes of reading, about 270
subagent minutes of audit and requote runs, about 30 of map runs, and
about 2 hours of CPU in the background (a usage-limit pause is waited
out, never cut around). No findings allowance: verification does not
dominate the scope.

**If a Criterion 3 stop becomes necessary, the cut line is F, then E**:
each moves to the backlog. Deferring approved work is a Class 3 decision
and is never made unilaterally.

**Full suite**: once, before the Manual Validation hand-over (F150),
under 3.14 after F. Every other gate is `python scripts/run_suite.py
--changed` until F switches the commands.

## Pre-flights performed at planning (SPRINT_PLANNING.md, capability pre-flight)

- **Phase 2 gates** (2026-12-11): PR #199 merged to develop (99cbb0a)
  and PR #205 to main (7ae663e, tagged `sprint-20`); no open sprint
  issue; the working tree clean except `.vscode/` and the telemetry
  files that are never staged. Dependency check: `uv pip list --outdated
  --system` lists anthropic 2.6.0 (latest 2.20.0), pytest 8.4.1 (9.2.0),
  pytest-xdist 3.8.0 (3.9.0), python-dotenv 1.1.0 (1.2.4); F takes each
  version up only where 3.14 needs it, and lists each change. No security
  advisory is named here. The gate on the refinement commit (61f1735):
  `run_suite.py --changed`, 755 passed.
- **The reading list** (snapshot as of 2026-12-11): 1,190 papers not
  read in full; 21 with no citation count. Places 1 to 56: 54 PDFs
  (1,560 pages) and 2 web pages. g853's images are in
  `References\QCi-site\applications\images\quantum-assisted-space-logistics-mission-planning\`
  with `IMAGES.txt`; Dunjko's page references 12 images, none saved.
  Places 34, 41 and 54 were read in an earlier sprint and never applied;
  they are read again in full.
- **Step 1 and step 2**: no PDF in `Papers\` newer than 2026-12-01.
  Christophe Pere's list head bc7e127e19 (2026-12-07T14:54:57Z), the
  commit Phase 1.2 recorded.
- **F167 and F157**: `scripts/sprint20_f157_requotes.py` has `draw`,
  `verify`, `check` with a fixed SEED; `manifests/sprint18_f146/AUDIT_PROMPT.md`
  exists. About 4,200 of the 4,672 "held in part" items remain
  (F157's card, 2026-12-08).
- **F165**: the F154 venv (3.12.10) holds fastembed 0.9.1, numpy 2.5.5
  and onnxruntime 1.32.0; `work\f154\` holds `vectors.npy`, `near.json`
  and `sample.json` from Sprint 20.
- **F164**: `python` is 3.12.10 from the machine PATH; `py -3.14` is
  3.14.10 with only pip installed; SQLite in 3.14 is 3.50.4; uv 0.9.17.
  14 hook commands start `python`; 43 documented commands in 20 files.
  `hsbc-qfraud-phase2` (13 python hooks) and `hsbc-quantum-fraud-2026`
  (11) use the same `python` (q2).
- **Plan-to-branch verification** (3.2.2.1): no Task A to F artifact
  exists (no Sprint 21 selection manifest; no batch parameter in the
  requote script; no change to AUDIT_PROMPT.md since Sprint 18; no
  reranker scores in `work\f154\`; nothing installed in `C:\Python314`).
  F114, F157, F160, F164, F165 and F167 are open cards.

## Decisions for the team lead

Stored in full in `docs/sprints/SPRINT_21_DECISIONS.md`; each answer is
recorded there, verbatim, dated from the clock.

- q1. Whether the UnderwriteBench leaderboard gets its own record:
  answered "q1. a" (2026-12-10).
- q2. How this repository reaches Python 3.14 without moving the other
  repositories on this computer (F164): answered "q2. a", then changed
  to "q2. c (venv)" (2026-12-12).
- q3. Which model reranks F165's 752,010 pairs, and how long the computer
  runs it: answered 2026-12-12 (measure quality, speed and CPU, pick the
  best); MiniLM picked, mean reciprocal rank 0.600 against bge's 0.578,
  at about a sixth of the CPU.

## Premise falsifier

**The premises**: (a) the 6 papers can be given a count or a reason (A);
(b) at least 60 papers can be read in full (B); (c) the audit's wrong
"held" has a shared cause a prompt change can fix (C); (d) most "held in
part" items need only longer quotes (D); (e) a reranker lifts known
relations above the embedding's order (E); (f) every package has a 3.14
build (F).

**What would disprove each**: (a) no source gives a count: the reason is
recorded, and the paper keeps its place; (b) a copy has no text: B notes
it and takes the next; (c) the rate after the change is inside the rate
before's interval: C reports it and the old prompt stays; (d) more than
10% of the batch says more than its paper: D reports the rate and stops
before the apply; (e) recall at the reranked top 1 is no better than the
embedding's 5 of 24: E reports it and recommends no F166 run; (f) a
package has no 3.14 wheel: F stops at step 1 and reports, before
anything is installed.

**The checks cannot merely confirm**: C's and D's controls carry known
answers; C's rate is measured against readers with the paper open; E's
recall is measured on relations judged before the screen existed; F's
tests are proven red by injection under 3.14.

## Risks

| Risk | Mitigation |
|---|---|
| 60 papers outrun the usage limits | Up to 5 readers; a pause is waited out, never cut around; progress files restart a reader where it stopped |
| An apply writes an undecided field | `sync_decided_assertion` only; a verified backup first; a second apply writes nothing |
| The new audit prompt misses what the old one caught | C measures both directions on the same 100, with controls |
| A requote says more than its paper | `require_verbatim` before any write; each overstatement named for sign-off |
| The reranker run slows the readers | It runs on the CPU in the background; readers are subagents and use little local CPU |
| The Python switch breaks a hook in mid-sprint | F runs last, after every store write; 3.12 stays installed; going back is one change to the hook commands |
| The switch moves the other repositories | q2 = c: a venv in this repository; the machine PATH unchanged |
| An agent writes a result by script or by edit | The i1 sentence in every prompt; `tests/test_reader_prompts.py` |
| A write reaches a sibling repository | Sibling repositories read only (q2's evidence was a read) |
| Session continuity | `sprint_status.json` note at every task start, with the clock time; readers' progress files |

## Definition of Done

- A: 6 papers each with a count or a reason, in the ranking manifest with source and date; the number left recorded
- B: 60 papers read in full, reviewed and applied once, each skipped paper noted with its reason; the 4 new list papers entered; Dunjko's page read with its images; the selection manifest; F114's card snapshot; a second apply writes nothing
- C: the wrong-"held" rate before and after with intervals; the prompt change and its test proven red; the count in doubt recorded with its date
- D: about 470 items decided and written, backup first; a second apply writes nothing; the re-check gives "held" for every requoted item; the count left recorded with its date
- E: recall by top-k and threshold, precision from the judged sample, both with intervals; the two models compared on the same pairs; the F166 forecast; scores kept with how they were computed
- F: every package's 3.14 check recorded; the hooks and documented commands on `.venv\Scripts\python.exe` and CI on 3.14, with the test proven red; each hook proven to fire; the repository venv built and both other venvs rebuilt; the full suite passed under 3.14; the CHANGELOG list of version changes
- CI green on the sprint PR (on 3.14) before Manual Validation

## Out of scope

F166 (depends on E), F161, F162 and F39 (not selected). F138 and F90
(HOLD). Any requote beyond D's batch. Any grade change from E. Any change
to the machine PATH (q2 = c). Any write to `hsbc-qfraud-phase2`,
`hsbc-quantum-fraud-2026` or `spamfilter-multi`.
