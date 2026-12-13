# Sprint 21 Decisions

Every question (q) and improvement (i) of Sprint 21, stored in full (F151,
team lead 2026-11-22: "please store all questions, decisions and
Improvement in full. If you still need an answer to one and it has
scrolled off the screen, always re-ask with the full contents every
time").

The rules:

- Each entry is written here, in the AUTHORITATIVE shape of
  `docs/SPRINT_RETROSPECTIVE.md`, BEFORE it is shown.
- A message that needs an answer shows EVERY open entry, pasted from this
  file unchanged. `.claude/hooks/block_procedural_question_stop.py` blocks a
  reply that asks an item not stored here, leaves out an open entry, or
  changes an entry's text.
- The answer is recorded under its entry, verbatim, with its date read
  from the clock: `- **Answer** (team lead, YYYY-MM-DD): "..."`. An entry
  with no Answer line is open.
- A fact that changes after asking goes in a dated `- Changed since asked
  (YYYY-MM-DD): ...` line under the entry; the entry is never edited.

## q1. Whether the UnderwriteBench leaderboard gets its own record (F163 step 3)
- Asked: 2026-12-09 (Sprint 21 Phase 1.4, backlog refinement)
- What it is: F163's last open step. Mancilla's post was read in Sprint
  20 (`mancilla-2026-bar-quantum-credit-models-substack`, 27 assertions,
  2026-12-04). It links one resource, the UnderwriteBench leaderboard
  (https://maximer-v.github.io/underwritebench/). The card left open
  whether the leaderboard is entered as its own record.
- What it prevents and/or catches: it prevents F163 staying open on a
  step no one decides, and it settles whether the store holds the board's
  own figures or only the post's account of them.
- Prevention or control: prevention.
- Long-term value: a. F163 closes, and the store keeps one source for
  the claim. b. the store holds the board's full table as a dated
  snapshot, which a later run can compare when the board changes.
- Evidence: checked 2026-12-09. The store holds
  `mancilla-underwritebench-setup` (HIGH): "The author states that
  UnderwriteBench is a personal project, a public leaderboard that scores
  six families of models on the same credit default task under one
  protocol". So the board and the post are the same author's work, and
  the board's figures are not an independent source. No record's
  `access` names the board's address. The board is a live page whose
  scores can change.
- Extends: F163's scope step (3); INTAKE_WORKFLOW.md section 85 (a web
  page is read with its images).
- Effort: a. about 5m (close the card). b. about 45m: save a dated copy
  of the board with its images, enter it through intake, and read it in
  full as one of F114's papers this sprint. c. about 5m now (a card).
- Options:
  - **a. (Recommendation)** Do not enter the board. Close F163: the
    post's 27 assertions already hold the board's setup and the results
    the author reports.
    - Pro: no effort; no live page to re-check; no second record from the
      same author that could look like agreement between two sources.
    - Con: figures that are on the board but not in the post (the full
      28-model table) stay out of the store.
  - **b.** Enter the board as its own reference record, a dated copy, and
    read it in full this sprint as one of F114's 60.
    - Pro: the full table, dated and quoted, for Phase 2's classical bar.
    - Con: about 45m; one of the 60 reads goes to a page by the same
      author; the copy goes stale as the board changes.
  - **c.** Card it for a later sprint.
    - Pro: decided later, with Phase 2's needs known.
    - Con: F163 stays open on one small step.
- **Answer** (team lead, 2026-12-10): "q1. a"

## q2. How this repository reaches Python 3.14 without moving the other repositories on this computer (F164)
- Asked: 2026-12-11 (Sprint 21 Phase 3, planning)
- What it is: F164's step 3 left open where the 3.14 packages go and how
  the hooks and commands find 3.14. Today `python` is 3.12 for every
  repository on this computer, from the machine PATH.
- What it prevents and/or catches: it prevents the move to 3.14 here from
  silently moving two other repositories' hooks to an interpreter that
  has none of their packages.
- Prevention or control: prevention.
- Long-term value: a. this repository runs on 3.14, with the interpreter
  named in each hook and command, and a test catches a bare `python`.
  b. every repository on this computer runs one interpreter. c. this
  repository's packages are kept apart from every other.
- Evidence: checked 2026-12-11.
  - `C:\python312\` and `C:\python312\Scripts\` are on the machine PATH,
    not the user PATH. `python` is 3.12.10. The `py` launcher's default
    is 3.14.10 (`C:\Python314\python.exe`), which holds only pip.
  - This repository's `.claude/settings.json` runs 14 hook commands as
    `python ...`. CI pins `python-version: "3.12"`. Its documents
    (`docs/`, `CLAUDE.md`, `README.md`, `.claude/skills/`) hold 43
    commands that start `python` in 20 files.
  - `hsbc-qfraud-phase2` runs 13 hook commands as `python ...` and
    `hsbc-quantum-fraud-2026` runs 11; both pin CI to 3.12.
    `spamfilter-multi` has no python hook. This repository cannot test
    or change those repositories (read only).
  - The packages this repository imports: pytest, numpy, defusedxml,
    anthropic, python-dotenv (global); fastembed and numpy (the F154
    venv, 3.12.10); rapidocr and onnxruntime (`ocr-venv`, 3.12.10).
- Extends: F164's step 3 and step 5.
- Effort: a. about 30m more than the card's 240m (14 hooks, 43 commands,
  CI, a test). b. about the card's 240m, plus your change to the machine
  PATH (it needs administrator rights). c. about 45m more than the card
  (as a, with longer paths and a venv to build and document).
- Options:
  - **a. (Recommendation)** Only this repository moves. The packages go
    into `C:\Python314`. Every hook, CI and every documented command here
    call `py -3.14`. A test fails on a hook or documented command that
    calls bare `python`. The machine PATH is not changed, so the other
    repositories stay on 3.12.
    - Pro: the other repositories are not touched; the interpreter is
      named in each command, so it cannot change under a PATH edit; going
      back is one change of the hook commands.
    - Con: `python` typed by hand in this repository still runs 3.12; the
      test catches it in documents and hooks, not in a terminal.
  - **b.** Every repository moves. The packages go into `C:\Python314`,
    and you move `C:\Python314` ahead of `C:\python312` on the machine
    PATH. No command changes.
    - Pro: one interpreter everywhere; no command text changes.
    - Con: the two HSBC repositories' 24 hooks move to 3.14 at the same
      moment, untested, without their packages; this session cannot test
      or fix them.
  - **c.** Only this repository moves, into its own 3.14 virtual
    environment at `D:\Data\Harold\github\EvidenceBasedDB\.venv`
    (ignored by git). Every hook, CI and documented command calls
    `.venv\Scripts\python.exe`.
    - Pro: this repository's packages are kept apart from every other
      repository's; a fresh build is one command from the requirements.
    - Con: the longest command text; the venv is rebuilt if the folder
      moves; about 15m more than a.
- Changed since asked (2026-12-12): the Evidence line "`spamfilter-multi`
  has no python hook" was wrong. Its search matched only commands that
  start `python`. Read again 2026-12-12: `spamfilter-multi` runs its 13
  hook commands as `py -3.14 ...`, since e33ee965 (2026-11-24, its Sprint
  86 Task 9), under its ADR-0051 (team lead, 2026-11-04: "yes, python
  3.14 is currently preferred"). That is option a's form. `hsbc-qfraud-phase2`
  has not moved: 13 hook commands `python ...`, CI `python-version:
  "3.12"`, its `.venv` on 3.12.10, and its `.venv` holds qci-client 5.0.3
  and eqc-models 0.22.1, which its own `docs/phase2/DIRAC_3S_SITE_SWEEP.md`
  records as requiring Python below 3.14 (lines 159 to 167). So under
  option b, Phase 2's hooks would move to 3.14 while its QCi packages
  cannot. Asked by the team lead 2026-12-12: "haven't all the active
  repositories already moved to 3.14 (spamfilter-multi and hsbc phase 2)?"
- **Answer** (team lead, 2026-12-12): "q2. a"
- **Answer** (team lead, 2026-12-12, changed): "Changing to q2. c (venv)"

## q3. Which model reranks F165's 752,010 pairs, and how long the computer runs it (F165)
- Asked: 2026-12-11 (Sprint 21 Phase 3, planning)
- What it is: F165 reranks each assertion's nearest 20 with a local
  cross-encoder. Its card names the two models the Sprint 20 spike timed
  but does not choose one.
- What it prevents and/or catches: it prevents a 12.7-hour CPU run
  being started, or skipped, on a model whose quality on this store no
  one has measured.
- Prevention or control: prevention.
- Long-term value: a. the full rerank, plus a measured answer to whether
  the slower model is worth its CPU time. b. the full rerank with the
  slower model only. c. both full reranks, compared on every pair.
- Evidence: Sprint 20 q15 (`docs/sprints/SPRINT_20_DECISIONS.md`), a
  2,000-pair spike on this computer's CPU, 2026-12-08:
  `Xenova/ms-marco-MiniLM-L-6-v2` scored 103 pairs a second (about 2.0
  hours for all 752,010); `BAAI/bge-reranker-base` scored 16 a second
  (about 12.7 hours). Speed only; neither one's quality is measured. The
  F154 venv holds fastembed 0.9.1 and onnxruntime 1.32.0 (CPU), checked
  2026-12-11.
- Extends: F165's "How"; Sprint 20 q15.
- Effort: a. about 2.0 hours of CPU for the full run, plus minutes for
  the slower model on the subset; the card's 240m of coordinator time.
  b. about 12.7 hours of CPU; the same coordinator time. c. about 14.7
  hours of CPU; about 30m more coordinator time to compare the two.
- Options:
  - **a. (Recommendation)** The faster model (MiniLM) reranks all
    752,010 pairs. The slower model (bge-reranker-base) scores only the
    nearest 20 of the assertions in the 24 known relations and the judged
    sample of about 300 pairs, so the two are compared on the same
    measured pairs.
    - Pro: about 2 hours of CPU; the comparison says, with numbers,
      whether a 12.7-hour run would change recall.
    - Con: if the slower model is better, its full run is a later
      decision, and F166 waits for it.
  - **b.** The slower model reranks all 752,010 pairs.
    - Pro: one run with the slower model, if it is the better one.
    - Con: about 12.7 hours of CPU, chosen before any measure of quality;
      the computer is slow for other work while it runs.
  - **c.** Both models rerank all 752,010 pairs.
    - Pro: the two compared on every pair.
    - Con: about 14.7 hours of CPU; most of the comparison's value comes
      from the measured pairs that a already scores with both.
- **Answer** (team lead, 2026-12-12): "q3. can you do a quick quality ranking of each, determine a value score based on quality, time in pairs per second and overall CPU time needed - then pick the best and ust it?"
- Outcome (2026-12-12, measured as asked; no write): a script outside the
  repository scored, with each model, the nearest 20 (by the 2026-12-04
  embedding, `work\f154\near.json`) of every assertion in a known relation
  whose partner is among them: 16 query sides, 11 of the 24 relations,
  320 pairs a model. Quality is the partner's best rank from either side.
  - Embedding order, no rerank: top-1 5/11, top-3 5/11, top-5 6/11, mean
    reciprocal rank 0.503.
  - `Xenova/ms-marco-MiniLM-L-6-v2`: top-1 6/11, top-3 6/11, top-5 6/11,
    mean reciprocal rank 0.600; 114 pairs a second; all 752,010 pairs
    about 1.8 CPU hours.
  - `BAAI/bge-reranker-base`: top-1 5/11, top-3 7/11, top-5 8/11, mean
    reciprocal rank 0.578; 18 pairs a second; about 11.3 CPU hours.
  - Value (gain in mean reciprocal rank over the embedding order, per CPU
    hour of the full run): MiniLM +0.097, 0.053 per hour; bge +0.075,
    0.0066 per hour, about 8 times less.
  - Picked: MiniLM, the higher quality by mean reciprocal rank and top-1,
    at about a sixth of the CPU. bge places more partners in the top 3 and
    5, but 11 relations are too few to tell those apart (one or two
    relations each). So F165 runs MiniLM only, and the subset comparison
    in option a is dropped as done.
