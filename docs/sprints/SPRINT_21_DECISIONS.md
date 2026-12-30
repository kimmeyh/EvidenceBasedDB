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

## q4. Whether the 5 F157 batch 2 items whose value says more than the paper take their cut values (F157)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task D)
- What it is: batch 2's readers, each with the paper open, found 5 of
  the 470 items state more than the paper does. Each reader wrote a cut
  value that says only what the paper holds, with verbatim quotes for
  it. The apply wrote the 462 short-quote fixes and left these 5 as
  they are, because a changed value is the team lead's call (as Sprint
  20 q7 was).
- What it prevents and/or catches: it catches 5 stored HIGH values that
  overstate their source:
  - `certrand-lemmas-5-5-to-5-7`: Lemma 5.6 needs K at least 4 T^2 2^B n
    samples, not K of order T^2 2^n.
  - `def-quantum-volume`: the paper defines log2(VQ) as the arg max of
    min(m, d(m)); it does not say the circuits have m qubits and depth m.
  - `qci-photons-page-is-overview`: the page says it is a high-level
    overview; it never says it holds no results or proofs.
  - `shao-sample-complexity`: the 1152 bound is a sufficient choice, not
    a minimum; the inner-layer count is a different formula.
  - `shmueli-gap-loss-gaussian`: the text that might tie the
    approximation to the bigger gap is scrambled; only the density
    reason is legible.
- Prevention or control: control.
- Long-term value: a. the 5 values say only what their papers hold, each
  with quotes that hold it. b. the values stay, graded LOW. c. no change.
- Evidence: `work\f157b2\out\r003.json`, `r006.json`, `r014.json` and
  `r017.json` (each item's "why", `cut_value` and `cut_basis`), read
  2026-12-13; INTAKE_WORKFLOW.md section 91.
- Extends: F157 batch 1's cuts (Sprint 20 q7).
- Effort: a. about 10m (a verified write of 5 values; a second apply
  writes 0). b. about 10m. c. none.
- Options:
  - **a. (Recommendation)** Write the 5 cut values, each with its
    quotes, after a verified backup.
    - Pro: the 5 values match their papers; the same handling as batch
      1's 6 cuts.
    - Con: the 5 values become narrower; consumer text that cites the old
      wording would need its own check.
  - **b.** Keep the 5 values and grade each LOW with the reader's reason.
    - Pro: the wording a consumer may cite is kept.
    - Con: 5 overstated values stay in the store.
  - **c.** Leave the 5 as they are.
    - Pro: no work.
    - Con: 5 HIGH values that overstate their papers stay HIGH.
- **Answer** (team lead, 2026-12-14): "q4. a. you can make these changes per your recommendation without consulting me in the future """The apply wrote the 462 short-quote fixes and left these 5 as they are, because a changed value is the team lead's call (as Sprint 20 q7 was).""""
## q5. Whether the 18 batch 2 "held" controls the readers found short take the readers' quotes (F157)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task D)
- What it is: each F157 run carried controls, items F146's audit called
  "held". In 18 of them the reader answered "quotes too short", and the
  coordinator read each value, its stored quotes and the reader's new
  quote and agreed: the value names a part no stored quote states. The
  18 are listed with their reasons in `AGREED_CONTROLS` in
  `scripts/sprint21_f157_batch2.py`; the apply did not write them.
- What it prevents and/or catches: it catches 18 more of the audit's
  wrong "held" (the class F167 measured at 34/99), and fixes them with
  the quotes the readers found.
- Prevention or control: control.
- Long-term value: a. the 18 hold on their quotes like the 462. b. the
  18 stay as they are until a later batch draws them.
- Evidence: the 18 ids, each with the part it misses, are in section 91
  of INTAKE_WORKFLOW.md and in `AGREED_CONTROLS`. Two examples:
  `li2024-device-g-and-q` (no stored quote names g as the photon-photon
  coupling coefficient) and
  `f151-hgb-default-l2-zero-unstable-at-extreme-imbalance` (no stored
  quote names the estimator class, the data or the metric).
- Extends: Sprint 20 q8 (batch 1's 12 controls fixed the same way).
- Effort: a. about 15m (the readers' quotes written by the same applier
  after a verified backup; a second apply writes 0). b. none.
- Options:
  - **a. (Recommendation)** Write the readers' quotes to the 18, as
    Sprint 20 q8 did for batch 1's 12.
    - Pro: 18 more items hold on their quotes; no later batch spends a
      read on them.
    - Con: about 15m; quotes only, no value changes.
  - **b.** Leave the 18 for a later batch.
    - Pro: no work now.
    - Con: 18 known short items stay short, and a later batch must find
      them again.
- **Answer** (team lead, 2026-12-14): "q5. a. you can make these changes per your recommendation without consulting me in the future"
## q6. What happens to the 2 batch 2 items whose paper's text layer cannot be read (F157)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task D)
- What it is: for `cao26-lemma-16-moment-generating` and
  `cao26-propositions-21-25-training`, the reader could not tell whether
  the quotes hold the value. The paper's text layer turns every symbol
  in the lemma, the propositions and Table II into replacement
  characters, so no bound can be quoted.
- What it prevents and/or catches: it prevents two HIGH items being
  counted as checked when their quotes cannot be checked.
- Prevention or control: control.
- Long-term value: a. the two are recorded with batch 1's 3 text-layer
  leftovers, the class a text quote cannot hold. b. the two read LOW
  until a copy with a usable text layer is found.
- Evidence: `work\f157b2\out\r002.json`, read 2026-12-13: "In the text
  layer of Lemma 16 and its proof the symbols are replacement
  characters, so the bound (B5), the observable and the number of
  samples cannot be read". Batch 1 left 3 items for the same reason
  (the F157 card, Sprint 20).
- Extends: F157 batch 1's leftovers.
- Effort: a. about 5m (a note in section 91 and the F157 card). b. about
  10m (a verified write of two grades).
- Options:
  - **a. (Recommendation)** Leave both HIGH and record them with batch
    1's 3 as items a text quote cannot hold.
    - Pro: a proved result is not downgraded for a defect in the PDF's
      text layer; the list of such items is kept in one place.
    - Con: two HIGH items keep quotes that do not show their bound.
  - **b.** Grade both LOW with the reason "the statement cannot be
    quoted from this copy".
    - Pro: every HIGH item has quotes that hold it.
    - Con: a result the paper proves reads as LOW.
- **Answer** (team lead, 2026-12-14): "q6. a"
## q7. Whether the f151 stored quote that is not verbatim in its source is replaced (F157)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task D)
- What it is: `f151-hgb-default-l2-zero-unstable-at-extreme-imbalance`
  (a Phase 2 result) stores the quote "Leading alternative not ruled
  out: a larger `min_samples_leaf`". The source file bolds the first
  words, so the stored text is not verbatim in it. The batch 2 reader
  found this; the quote was stored that way at intake.
- What it prevents and/or catches: it catches a stored quote that a
  verbatim check of its own source cannot find.
- Prevention or control: control.
- Long-term value: a. every quote of this item is found verbatim in its
  source. b. the defect stays, recorded.
- Evidence: INTAKE_WORKFLOW.md section 91; the r019 reader's result in
  `work\f157b2\out\r019.json`.
- Extends: q5 (the same item is one of the 18 agreed controls).
- Effort: a. about 5m, in the same verified write as q5. b. none.
- Options:
  - **a. (Recommendation)** Replace the stored quote with two verbatim
    pieces of the source, "Leading alternative not ruled out" and "a
    larger `min_samples_leaf`, which also limits small leaves", in the
    same write as q5.
    - Pro: both pieces pass a verbatim check; no markdown asterisks;
      one write covers q5 and q7.
    - Con: one quote becomes two.
  - **b.** Leave it, recorded in section 91.
    - Pro: no work.
    - Con: one stored quote fails a verbatim check of its own source.
- **Answer** (team lead, 2026-12-14): "q7. a. you can make these changes per your recommendation without consulting me in the future"
## q8. When the 68 requoted items still "held in part" after the re-check are read again (F157)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task D)
- What it is: the re-check by F167's part-by-part prompt held 394 of the
  462 requoted items; 68 are still "held in part". The reasons the
  readers gave are mostly a formula the text layer garbles (a lost
  square root, a lost exponent, a cut-off bound) or a quote that stops
  before a qualifier.
- What it prevents and/or catches: it prevents 68 items being counted as
  fixed when a part of each value still has no quote.
- Prevention or control: control.
- Long-term value: a. the 68 get a second read, from the rendered pages,
  in the next batch. b. they get it this sprint. c. they stay as they
  are.
- Evidence: `python -X utf8 scripts/sprint21_f157_batch2.py
  recheck-report`, 2026-12-13: "19 runs, 462 requoted items: {'held':
  394, 'held in part': 68}" and "held now: 394/462 = 85.3% (95% interval
  81.8% to 88.2%)". Batch 1's 17 left were read again the same way
  (Sprint 20 q14).
- Extends: Sprint 20 q14.
- Effort: a. about 45m in Sprint 22, inside F157's share. b. about 45m
  more this sprint, outside the approved scope. c. none.
- Options:
  - **a. (Recommendation)** Read the 68 again first in Sprint 22's F157
    batch, from the rendered pages where the text layer fails.
    - Pro: inside a planned batch; no change to this sprint's scope.
    - Con: the 68 wait one sprint.
  - **b.** Read them again this sprint.
    - Pro: batch 2 closes complete.
    - Con: about 45m added to an approved scope.
  - **c.** Leave them.
    - Pro: no work.
    - Con: 68 known short items stay short.
- **Answer** (team lead, 2026-12-14): "q8. c"
## q9. 7 stored HIGH assertions whose proof takes a step from another paper (F114)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task B, F114 sign-off)
- What it is: Sprint 21's reviewers would regrade 7 stored HIGHs LOW,
  because each proof takes a key step from a paper the store has not
  read. It is the same class as Sprint 20 q10, which the team lead
  answered "regrade all of them MODERATE":
  - g161-r3 `shallow-circuit-learning-poly-time`: the 2D-state half rests
    on Theorem 9, whose proof takes the main result of [84]; the value
    also omits that the time is polynomial only for constant depth.
  - g167-r1 `vqc-qsvm-solve-k-forrelation`: proved on top of Aaronson and
    Ambainis [26] (the circuit identity, Theorem 2, the Theorem 1
    gadget); the VQC bias interval is printed with a sign error.
  - g227-r1 `hva-local-hamiltonian-gradients-not-exponentially-small`:
    proved only for short times (Proposition 1); long times rest on
    numerics and a conjecture; Proposition 3 rests on Ref. [48]. The
    narrowed value says so.
  - g282-r1 `qelm-exponential-concentration`: Theorems 4 and 5 are
    proved; Theorem 6 uses a lemma from Ref. [30], and "useless
    input-agnostic oracles" is the authors' reading.
  - g748 `pqc-can-fit-arbitrary-labels-theorem`: Theorem 2's proof takes
    its amplitude-encoding step from Ref. [94]; the value drops the
    poly(n) conditions.
  - g880 `qrc-dissipation-universality-proof`: Appendix B rests on
    lemmas and theorems of [36], [100], [101] and [102] and needs
    spatial multiplexing, which the value omits.
  - g928 `quantum-perceptron-universal-approximator`: the proof rests on
    Cybenko's theorem [43] and drops the quantum fluctuation term. The
    narrowed value carries the conditions.
- What it prevents and/or catches: it prevents a HIGH on a result whose
  proof rests on another paper's theorem, or on a value that drops its
  conditions.
- Prevention or control: control.
- Long-term value: the 7 are graded by the same rule as Sprint 20's 10.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\<group>.pending.json`
  for each group, written 2026-12-12 and 2026-12-13, with each value,
  anchor and reason.
- Extends: F114; F129; Sprint 20 q10.
- Effort: none beyond the planned apply, for every option.
- Options:
  - **a. (Recommendation)** Set all 7 MODERATE, with each reviewer's
    value and reason, as Sprint 20 q10's answer did. Name any you want
    another grade ("q9. a except <id> low").
    - Pro: one rule across two sprints; the reasons are recorded.
    - Con: 7 fewer HIGHs.
  - **b.** Regrade all 7 LOW, as the reviewers proposed.
    - Pro: the reviewers' rule, unchanged.
    - Con: differs from Sprint 20's answer for the same class.
  - **c.** Keep all 7 HIGH as stored.
    - Pro: no grade changes.
    - Con: 7 HIGHs rest on steps from papers the store has not read.
- **Answer** (team lead, 2026-12-14): "q9. c and target the unread papers for the next sprint"
## q10. 3 stored grades whose values hold one strong and one weak claim (F114)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task B, F114 sign-off)
- What it is: in each value, one half is a stated limit (HIGH) and the
  other half is a measured result or the authors' claim (LOW). The
  reviewer graded the whole by the weaker half, which would make it LOW.
  It is the same class as Sprint 20 q11, answered "a" (split):
  - g687 `belis-limits-nq4-no-preclusion`: "for nq = 4 the quantum model
    consistently performs worse" (measured, p.7, Fig. 4a) and "our
    findings do not preclude other classical algorithms" (stated limit,
    p.8).
  - g928 `quantum-perceptron-proof-neglects-quantum-fluctuations`: "the
    demonstration is a classical limit and neglects the quantum
    fluctuations" (stated limit, Supplement VIII, p.8) and "contains the
    classical neural network as a limit and therefore satisfies the
    universal approximation theorem" (the authors' claim, p.2).
  - g291-r1 `zhang-generalization-open`: "a proof of the generalization
    scaling is open" (stated limit, p.4) and "1/N scaling agrees with
    classical machine learning" (the authors' comparison with cited
    work).
- What it prevents and/or catches: it prevents a HIGH on a value with a
  claim its paper does not support, and it prevents losing the HIGH
  half.
- Prevention or control: control.
- Long-term value: each value says one thing at one grade.
- Evidence: `escalations\g687.pending.json`, `g928.pending.json` and
  `g291-r1.pending.json` in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\`, 2026-12-12 and
  2026-12-13.
- Extends: F114; Sprint 20 q11.
- Effort: a. about 30m: 3 values cut to their stated-limit halves and 3
  new LOW assertions added, in the planned apply. b. none.
- Options:
  - **a. (Recommendation)** Split each: the stated-limit half stays
    HIGH, and the other half becomes a new LOW assertion with its reason.
    - Pro: nothing is lost; each grade fits its claim; matches Sprint 20
      q11.
    - Con: about 30 minutes more.
  - **b.** Regrade each whole value LOW.
    - Pro: no new assertions.
    - Con: 3 HIGH stated limits are recorded as LOW.
- **Answer** (team lead, 2026-12-14): "q10. a. you can make these changes per your recommendation without consulting me in the future"
## q11. 11 stored HIGH assertions that are the authors' claim, or a proof the paper leaves incomplete (F114)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task B, F114 sign-off)
- What it is: the reviewers would regrade 11 stored HIGHs LOW. None
  rests on another paper; each is the authors' own reading, a hedged
  claim, a simulated result stated as general, or a proof the paper
  does not finish:
  - g160-r3 `nisqrc-memory-tradeoff`: "a fundamental trade-off" is
    asserted, with numerical support only (Fig 2b,c).
  - g165-r2 `innocenti-qelm-nonlinearity-from-encoding`: "the only
    possible source" overstates a single-injection argument; Section IV
    shows nonlinear functionals with multiple injections.
  - g165-r2 `innocenti-qelm-sampling-noise`: a simulated result stated
    for "any property-reconstruction protocol".
  - g165-r2 `innocenti-qelm-training-analogy`: an analogy, the authors'
    interpretation.
  - g218-r1 `classical-fourier-algorithm-complexity`: the abstract's
    level-m bound O(N 2^m) is never derived; the body derives only the
    whole-expansion bound, informally.
  - g229-r1 `zx-method-not-complete`: Theorem 2's proof is a
    counterexample (Fig. 9 and 10) that rests on a matrix computation
    the paper calls "tedious" and does not show.
  - g233-r1 `quantum-bound-stronger-than-classical`: "apparently
    stronger", a hedged comparison.
  - g233-r1 `quantum-nfl-lower-bound`: the proof uses Eq. (5) with a
    fragmentary derivation and a Haar-guess step that is not derived.
  - g252-r2 `barren-plateau-mitigation-proof`: the variance formula it
    rests on, Eq. (30), is asserted, not proved, for the tanh loss. The
    narrowed value carries the Haar and super-polynomial conditions.
  - g282-r1 `qelm-random-reservoir-unscalable`: "strongly indicates ...
    unscalable" is the authors' reading of a one-line Theorem 3 and
    numerics.
  - g291-r1 `zhang-quddpm-proposal`: the value turns an aim ("to enable
    efficiently trainable") into a fact, and the expressivity claim is
    argued only in outline.
- What it prevents and/or catches: it prevents a HIGH on a claim its own
  paper does not prove or measure.
- Prevention or control: control.
- Long-term value: stored HIGHs match the rule the reviews use.
- Evidence: `escalations\<group>.pending.json` for g160-r3, g165-r2,
  g218-r1, g229-r1, g233-r1, g252-r2, g282-r1 and g291-r1 in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\`, 2026-12-12 and
  2026-12-13.
- Extends: F114; F129.
- Effort: none beyond the planned apply, for every option.
- Options:
  - **a. (Recommendation)** Regrade all 11 LOW, each with its
    reviewer's value and reason. Name any you want kept ("q11. a except
    <id>").
    - Pro: one rule for every grade; the reasons are recorded.
    - Con: 11 fewer HIGHs.
  - **b.** Set all 11 MODERATE.
    - Pro: a smaller step down.
    - Con: MODERATE has so far meant a step taken from another paper
      (Sprint 20 q10); these rest on no paper.
  - **c.** Keep all 11 HIGH as stored.
    - Pro: no grade changes.
    - Con: 11 HIGHs on claims their papers do not settle.
- **Answer** (team lead, 2026-12-14): "q11. b. you can make these changes per your recommendation without consulting me in the future"
## q12. 1 stored HIGH whose corrected value has one error of its own (F114)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task B, F114 sign-off)
- What it is: g254-r1 `obppp-complexity` (Shao 2024). The reader's
  narrowed value adds Theorem 1's conditions (Eq. 2, sparse O and rho,
  a fixed minimal noise rate) and the Case 2 quasi-polynomial limit.
  The reviewer found it also says "the target error" must be fixed:
  Theorem 1 takes any epsilon, and only the Case 2 polynomial relation
  needs a fixed ||O||/epsilon and delta (Section III, p.4). The reviewer
  graded the value LOW for that error, and said a corrected value could
  be HIGH on proved result.
- What it prevents and/or catches: it prevents a wrong condition entering
  the store, and a proved theorem losing its HIGH over a wording slip.
- Prevention or control: control.
- Long-term value: one correct value at its earned grade.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\g254-r1.pending.json`,
  2026-12-13.
- Extends: F114.
- Effort: a. about 10m: the coordinator removes "and the target error"
  and adds the Case 2 condition, with the quotes checked, in the
  planned apply. b. none. c. none.
- Options:
  - **a. (Recommendation)** Correct the value (fixed noise rate only;
    Case 2's polynomial relation needs a fixed ||O||/epsilon and delta)
    and keep it HIGH on proved result.
    - Pro: the theorem keeps its grade; the conditions are right.
    - Con: a coordinator's fix to a reader's value, about 10 minutes.
  - **b.** Take the reader's value as it is, graded LOW.
    - Pro: no edit.
    - Con: a wrong condition enters the store.
  - **c.** Keep the stored value and HIGH.
    - Pro: no change.
    - Con: the stored value omits every condition of Theorem 1.
- **Answer** (team lead, 2026-12-14): "q12. A"
## q13. 1 stored LOW that its reviewer would regrade HIGH (F114)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task B, F114 sign-off)
- What it is: g928 `quantum-perceptron-numerical-only-hardware-cited`
  (Torrontegui 2019). The narrowed value says only what the paper
  states about its own example: it trains a small network classically
  to detect primes, it is overfitted with the training and test sets
  the same, and it "does not measure the predictive power" (Supplement
  XI.B and XI.C, p.10; Section VI, p.4). The reviewer graded it HIGH on
  stated limit. The stored value also held the Fig. 3b claim, which the
  reader entered separately.
- What it prevents and/or catches: it prevents a stated limit of the
  paper's own work staying LOW.
- Prevention or control: control.
- Long-term value: the same rule as Sprint 20 q13, applied upward.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\g928.pending.json`,
  2026-12-12.
- Extends: F114; Sprint 20 q13.
- Effort: none beyond the planned apply.
- Options:
  - **a. (Recommendation)** Regrade it HIGH on stated limit, with the
    narrowed value.
    - Pro: the grade fits what the paper says about itself.
    - Con: none found.
  - **b.** Keep it LOW, with the narrowed value.
    - Pro: no grade change.
    - Con: a stated limit graded as a claim.
- **Answer** (team lead, 2026-12-14): "q13. a"
## q14. What happens to the 2 local source copies whose SHA-256 no longer matches the store (F164 finding)
- Asked: 2026-12-13 (Sprint 21 Phase 4, Task F)
- What it is: Task F's dry run of `scripts/check_local_sources.py` under
  Python 3.14 found 2 of 1,887 local copies changed since their hash was
  recorded (1,874 unchanged; 11 folders not hashed). Both changes predate
  this sprint, and Python 3.14 did not cause them:
  - `hsbc-qfraud-phase2-f152-sprint28-result`:
    `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F152_EXP2_RESULT.md`,
    last changed in Phase 2's commit d8a8e08 ("apply the D9 claim audit
    of the preregistration draft"), file date 2026-11-18.
  - `mancilla-2026-bar-quantum-credit-models-substack`:
    `D:\Data\Harold\EvidenceBasedDB\References\bundles\mancilla-2026-bar-quantum-credit-models-substack.md`,
    file date 2026-12-04.
- What it prevents and/or catches: it catches stored assertions whose
  source text may have changed under them. Nothing runs this check on a
  schedule, so the drift went unseen until now.
- Prevention or control: control.
- Long-term value: each stored value still matches the text it cites.
- Evidence: `.venv/Scripts/python.exe -X utf8 scripts/check_local_sources.py`,
  2026-12-13: "1887 local-access record(s): 2 local copy changed (SHA-256
  differs), 1874 local copy present (SHA-256 unchanged), 11 local copy
  present (a folder; not hashed)".
- Extends: the "Determinate facts are COMPUTED" rule (a changed
  fingerprint is the evidence to compute again).
- Effort: a. about 5m now (a card); about 30m in a later sprint. b. about
  30m added to this sprint. c. none.
- Options:
  - **a. (Recommendation)** Card it as F168 (Priority 40): read each
    changed copy against the assertions that cite it, then re-record its
    hash or re-read it; and run the check at each Phase 1.3.
    - Pro: no change to this sprint's approved scope; nothing is lost.
    - Con: the 2 records wait until a sprint selects the card.
  - **b.** Do it this sprint.
    - Pro: closed now.
    - Con: about 30 minutes added to an approved scope.
  - **c.** Leave it.
    - Pro: no work.
    - Con: 2 records cite text that may have changed, and the next drift
      is found only by chance.
- **Answer** (team lead, 2026-12-14): "q14. c"

## i1. The CHANGELOG date guard also measures against today, at the desk
- Asked: 2026-12-26 (Sprint 21 Phase 7, retrospective)
- What it is: `tests/test_changelog_currency.py` measures the newest
  CHANGELOG heading date against the later of the newest commit and
  today's date, when it runs off CI. On CI it measures against the
  newest commit only, as now.
- What it prevents and/or catches: it catches, in the gate before a
  commit, a heading the commit itself makes too old. The gate measures
  against the last commit, but the commit being made carries today's
  date, so the gate passed and CI failed.
- Prevention or control: control (it finds the stale heading before
  the push, not after).
- Long-term value: a sprint that runs past five days on one CHANGELOG
  heading fails at the desk, every time, not on CI.
- Evidence: the gate passed at 2026-12-15 08:3x with 774de8f
  (2026-12-14) as the newest commit: heading 2026-12-09, a gap of 5.
  Commit 3b4a8f5 (2026-12-15) made the gap 6, and CI run 49554742014
  failed: "the newest CHANGELOG entry is 2026-12-09 but the newest
  commit is 2026-12-15, a gap of 6 days". Cost: one red push, a second
  gate (about 5 minutes), and the fix in 546fba9.
- Extends: F70's currency guard; Sprint 20 retrospective i2 (every
  SUITE line names the branch's last CI result).
- Effort: a. about 15m, one test file; run cost under 1 s per gate and
  per CI run. b. about 5m, one line. c. 0.
- Options:
  - **a. (Recommendation)** Now: the test uses the later of the newest
    commit and today when the `CI` environment variable is not set;
    proven red with a heading 6 days before today.
    - Pro: the gate fails before the commit, on the cause CI found.
    - Con: a CI run started again days later still measures against the
      commit, as now, so CI cannot catch it alone.
  - **b.** A line in the workflow: widen the heading's range on each
    commit day.
    - Pro: 5 minutes.
    - Con: nothing enforces it; the rule is one more thing to remember.
  - **c.** Skip, track.
    - Pro: no work.
    - Con: the next sprint past five days fails on CI again.
- **Answer** (team lead, 2026-12-27): "i1. c i2. a i3. a"
- Changed since asked (2026-12-27): option a had been applied as
  recommended in e12fc96; it was taken out at this answer (the test
  restored to its version before e12fc96). Tracked: if a CHANGELOG
  heading passes the gate and fails CI again, this item is raised again.

## i2. The validation-step runner refuses a spot-check, a test run or a dry run
- Asked: 2026-12-26 (Sprint 21 Phase 7, retrospective)
- What it is: `scripts/validation_steps.py` fails a step whose command
  runs `scripts/view.py`, pytest, `scripts/run_suite.py`, or carries
  `--dry-run`, with the reason: these are Claude's checks, reported in
  one line, never a Manual Validation step. Its docstring example, a
  `view.py` step, becomes a decision step's shape.
- What it prevents and/or catches: it prevents a hand-over whose steps
  are Claude's own checks. The script's own example showed a `view.py`
  step, so each sprint's file copied that shape.
- Prevention or control: prevention for the example (the template no
  longer shows the wrong shape); control for the refusal.
- Long-term value: Manual Validation holds only end-user functions and
  the team lead's decisions, as the workflow says, without the team
  lead having to say so again.
- Evidence: every step of Sprints 19, 20 and 21's validation files is a
  `view.py` look, `gh pr view` or a version print (checked 2026-12-26).
  Team lead, 2026-12-14: "These are not 'Manual Validation Steps'. If
  you ran them and they worked without error, they are are accepted."
  The rule was already in `docs/SPRINT_EXECUTION_WORKFLOW.md` ("a data
  spot-check is never a Manual Validation step").
- Extends: Sprint 19 retrospective i1 (`validation_steps.py`); the
  workflow's "What Manual Validation is, and is not".
- Effort: a. about 25m, the script and its test; run cost none (it runs
  once per sprint). b. about 5m, the docstring only. c. 0.
- Options:
  - **a. (Recommendation)** Now: the refusal and the new example, with a
    test proven red without the refusal.
    - Pro: the wrong shape fails when the file is run, before the
      hand-over.
    - Con: a pattern list cannot see every spot-check (for example a
      `python -c` that reads the store).
  - **b.** Change the docstring example only.
    - Pro: 5 minutes.
    - Con: nothing stops the next `view.py` step.
  - **c.** Skip, track.
    - Pro: no work.
    - Con: the shape the team lead rejected stays the template.
- **Answer** (team lead, 2026-12-27): "i1. c i2. a i3. a"

## i3. One tool for a team lead's regrade at Manual Validation
- Asked: 2026-12-26 (Sprint 21 Phase 7, retrospective)
- What it is: a card for one script that writes a team lead's grade
  decision to named confirmed rows (certainty and its reason only,
  quotes checked, verified backup first), driven by a small JSON file,
  in place of a new one-off script each sprint.
- What it prevents and/or catches: it prevents a new script, with its
  own test, each time a Manual Validation answer regrades rows the
  apply does not rewrite.
- Prevention or control: prevention.
- Long-term value: a regrade answer is written in minutes, by one
  tested path.
- Evidence: three one-off scripts in three sprints:
  `scripts/sprint17_q29_q31_grades.py`, `scripts/sprint18_q7_grades.py`
  (80 lines), `scripts/sprint21_mv_q9_grades.py` (94 lines), each with
  its own test. Sprint 21's took about 20 minutes, and the apply's dry
  run had to be read twice to find the rows it would not write.
- Extends: `sync_decided_assertion`, `require_verbatim`,
  `backup_before_write`.
- Effort: a. about 5m now (the card); about 90m in a later sprint. b.
  about 90m now. c. 0.
- Options:
  - **a. (Recommendation)** Card it as F171, Priority 40.
    - Pro: no change to this sprint's scope; the cost is paid once.
    - Con: the next regrade before it is built needs one more script.
  - **b.** Build it now.
    - Pro: ready for Sprint 22's Manual Validation.
    - Con: about 90 minutes added after the hand-over.
  - **c.** Skip, track.
    - Pro: no work.
    - Con: a fourth one-off script is likely.
- **Answer** (team lead, 2026-12-27): "i1. c i2. a i3. a"
