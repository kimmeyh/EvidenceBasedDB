que# Sprint 19 Decisions

Every question (q) and improvement (i) of Sprint 19, stored in full (F151,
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

q1 to q7 were asked before this file existed (Task A builds it) and are
back-filled here from the messages that showed them. q5 was shown twice:
once with ledger-order options, then revised after the team lead asked,
"Did F57 have a relative rating system that could be applied to the new
combined list?"; the revised entry is the one answered.

## q1. Where the 306 papers read only in part belong
- Asked: 2026-11-24 (the Sprint 19 plan draft)
- What it is: 306 papers were read in part in Sprints 9 to 12, before the
  2026-10-25 rule that every read is full. They are outside F114's ledger
  and are at `read`, so F57 ("seen and screened") does not hold them
  either. No card reads them again.
- What it prevents and/or catches: it prevents 306 papers keeping partial
  claims forever because no card names them.
- Prevention or control: prevention.
- Long-term value: every paper in the store is read in full, as the
  2026-10-25 rule asks.
- Evidence: the 1,507 records with no full read reconcile exactly (858 +
  306 + 168 + 173 + 2); 279 of the 306 have a local copy.
- Extends: F57 and the 2026-10-25 full-read rule.
- Effort: about 10m to change the card; the reads about 8,000 pages and
  about 7,900 agent minutes over later sprints.
- Options:
  - **a. (Recommendation)** The 306 added to F57 as its second list, read
    after F57's never-read papers, in F57's order.
    - Pro: one card holds every paper outside the ledger.
    - Con: F57 grows from 151 to 457 papers.
  - **b.** A new card for the 306, with its own priority.
    - Pro: its priority is set apart from F57's.
    - Con: one more permanent card; the two share an order rule.
  - **c.** No change: the 306 keep their partial reads.
    - Pro: no reading time spent.
    - Con: they stay outside the full-read rule, unlisted.
- **Answer** (team lead, 2026-11-25): "a. but as a combined list with a note as to what needs to be done for each paper (fields - full read, local,...). Update priorities across the combined list using the F114 priority method." Then: "Add the 306 to F114 list before updating the combined list with re-calculated priorities using the F114 method."

## q2. How F57's 30 are filled, when at most 29 have a free copy
- Asked: 2026-11-24 (the Sprint 19 plan draft)
- What it is: of F57's 151 papers, 29 have a free copy (fetcher dry run),
  and some of those links may refuse a download.
- What it prevents and/or catches: it prevents a release that silently
  reads fewer than asked, or fills with papers not chosen.
- Prevention or control: prevention.
- Long-term value: each release says where its papers came from.
- Evidence: the dry run of 2026-11-24; 122 with no free copy.
- Extends: F57's known limit (a record with no free copy cannot reach
  `read`).
- Effort: about the same in every option, about 26 agent minutes per
  paper.
- Options:
  - **a. (Recommendation)** Every F57 paper whose copy downloads (up to
    29), then the rest of the 30 from the top of q1's 306.
    - Pro: 30 papers read, as asked.
    - Con: a few of the 30 are re-reads of papers read in part.
  - **b.** Only the F57 papers whose copies download, no fill.
    - Pro: only never-read papers.
    - Con: fewer than 30.
  - **c.** The fill from F114's ledger instead.
    - Pro: no change to F57's card.
    - Con: F114 reads more than the 40 set, under F57's name.
- **Answer** (team lead, 2026-11-25): "after combining the F57 and F114 lists per q1, the combined number should be 60 (not this is new now that they are combined) that have free copies."

## q3. Which ledger papers make up F114's 39
- Asked: 2026-11-24 (the Sprint 19 plan draft)
- What it is: F114's card says "the ledger, in its order". The first
  groups not read in full are g157 to g294 (688 papers read in part);
  Sprints 17 and 18 skipped them without saying why.
- What it prevents and/or catches: it prevents the skip continuing as an
  unstated rule.
- Prevention or control: control (it records the order).
- Long-term value: the card says the order every release follows.
- Evidence: `scripts/sprint13_g_status.py` reports g157 to g294 as `not
  started`.
- Extends: F114's order rule; q20's split (2026-11-09).
- Effort: about 5m; the same reading time either way.
- Options:
  - **a. (Recommendation)** Never-read papers first (g372 onward), then
    g157 to g294.
    - Pro: each read adds claims to a paper that has none.
    - Con: the 688 read-in-part papers wait about 4 more sprints.
  - **b.** The card's literal order: g157 onward.
    - Pro: the card's words, unchanged.
    - Con: papers with no claims wait longer.
- **Answer** (team lead, 2026-11-25): "If there are 1,507 records with no full read """The 1,507 records with no full read add up exactly: 858 + 306 + 168 + 173 + 2""" For every one that is not read, add the next one so that 60 total can be read. Make sense?" The order itself was decided by q5.

## q4. The plan
- Asked: 2026-11-24 (the Sprint 19 plan draft); re-shown 2026-11-25
- What it is: the Sprint 19 plan, Tasks A to G, rewritten from the
  answers as Tasks A to F (one 60-paper reading task).
- What it prevents and/or catches: approval opens the auto-advance window;
  without it no task starts.
- Prevention or control: control.
- Long-term value: a defined sprint.
- Evidence: the plan's pre-flights.
- Extends: Phase 3.7.
- Effort: about 503 coordinator minutes plus about 1,800 agent minutes of
  reading, as first drafted.
- Options:
  - **a. (Recommendation)** The plan approved as written (later: as
    rewritten from the answers).
    - Pro: work starts now.
    - Con: none known.
  - **b.** Approved with changes named (later: the rewritten plan reviewed
    first).
    - Pro: changes absorbed before work starts.
    - Con: one more round.
- **Answer** (team lead, 2026-11-25): "Sprint plan approved as amended (with any comments I provided), proceed with execution. All Sprint tasks and sub-tasks are approved."

## q5. How the combined list is ordered
- Asked: 2026-11-25 (revised the same day)
- What it is: after the 306 and F57's 151 join F114's ledger, the list
  needs one priority rule. F114's method is (1) new PDFs in `Papers\`, (2)
  new papers on Christophe Pere's list, (3) papers named, (4) the ledger
  in its order, which is alphabetical inside its buckets, not a relevance
  ranking.
- What it prevents and/or catches: it prevents an alphabetical order
  deciding which papers are read first.
- Prevention or control: control.
- Long-term value: every sprint reads the most relevant remaining papers,
  by one rule.
- Evidence: the ledger script's docstring; F57's ranking, used in Sprints
  9 to 13 and 17; about 299 never-read and 1,016 read-in-part readable
  papers (2026-11-24).
- Extends: F114's order rule and F57's relevance ranking.
- Effort: about 20m in the list script, plus a few minutes of OpenAlex
  requests at each selection.
- Options:
  - **a. (Recommendation)** Steps 1 to 3, then every never-read paper,
    then every paper read in part, each part by F57's ranking (context,
    then citations).
    - Pro: papers with no claims first, the most relevant of each part
      first.
    - Con: the read-in-part papers wait until the never-read ones with a
      copy are done.
  - **b.** Steps 1 to 3, then the whole list by F57's ranking, mixed.
    - Pro: the most relevant paper is always next.
    - Con: some sprints re-read papers with partial claims while never-read
      papers wait.
  - **c.** Steps 1 to 3, then the ledger in its existing order, new groups
    appended.
    - Pro: no counts needed.
    - Con: the order stays alphabetical.
- **Answer** (team lead, 2026-11-25): "b - for all the papers with no abstracts and citations in order to relative prioritize - add a backlog item across 4 sprints to read the abstract and citations (see the old F57 ranking process) and update the F114 list item with the updated priority. F114 continues with the highest priority N items where the paper can be read in each sprint."

## q6. Where the combined list lives
- Asked: 2026-11-25
- What it is: the combined list, with a note for each paper.
- What it prevents and/or catches: it prevents a hand-kept list that
  drifts from the store (determinate facts are computed, never stored).
- Prevention or control: prevention.
- Long-term value: the list is current every time it runs.
- Evidence: the hand-download list already works this way
  (`scripts/hand_download_list.py`).
- Extends: the hand-download list and F114's ledger.
- Effort: about 60m for option a, inside the reading task.
- Options:
  - **a. (Recommendation)** A read-only `scripts/reading_list.py`, one line
    per paper (group, context, citations, what it needs, its copy), with a
    test that fails on a paper listed twice or a readable paper missing.
    - Pro: computed, never stale, one place to look.
    - Con: about 60m to build.
  - **b.** A one-time list in the master plan.
    - Pro: about 30m less now.
    - Con: stale after the first read.
- **Answer** (team lead, 2026-11-25): "a"

## q7. What happens to F57's card
- Asked: 2026-11-25
- What it is: once its papers join F114's ledger, F57 holds no papers of
  its own.
- What it prevents and/or catches: it prevents two cards claiming the same
  papers.
- Prevention or control: prevention.
- Long-term value: one card reads every paper.
- Evidence: on 2026-11-05 F95 and F98 were folded into F114 the same way.
- Extends: that 2026-11-05 decision.
- Effort: about 10m.
- Options:
  - **a. (Recommendation)** F57 folded into F114: its ranking becomes
    F114's priority method; at each release F114 adds the papers intake
    entered at `seen` since the last release; the card removed, its
    history in git.
    - Pro: one card, one list, one ranking.
    - Con: F57's history only in git.
  - **b.** F57 kept as a permanent card that only feeds new `seen` papers
    to F114's ledger.
    - Pro: its card stays in the master plan.
    - Con: a card that reads nothing.
- **Answer** (team lead, 2026-11-25): "a - and any new "seen" papers get added to the f114 list (when it runs next sprint)"

## q8. The grade of the two Cyc HIGH items in F152
- Asked: 2026-11-28
- What it is: 2 of F152's 20 "not held" HIGH items come from code, not
  from a paper. `cyc-2009-thirteen-weighted-strategic-heuristics` lists
  13 scaling factors from the 2009 Cyc Java source.
  `cyc-22-predicates-have-special-hl-support` counts 22 HLPredicate
  instances in the OpenCyc export. Both values were checked against
  their source on 2026-11-25: the factors are the Java constants, and a
  recount of the export gives 22. The quote check cannot read a code
  folder or an OWL archive, so no quote can "hold" either value. The
  plan says an item no quote can hold is graded LOW. But every store
  write runs the quote check on the value, so a LOW cannot be written
  either: the value's numbers are not in its quotes, whatever its grade.
  A count ("22") can never be in a quote.
- What it prevents and/or catches: it prevents a correct, checked value
  being graded LOW only because the checker cannot read its kind of
  source.
- Prevention or control: control.
- Long-term value: these are determinate facts. The project rule is that
  a determinate fact is computed by a resolver, never stored as a copy.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f152\proposals_other.json`
  proposes LOW for both; the check results are in the sprint_status note
  of 2026-11-25.
- Extends: F152 (Task E) and the "determinate facts are computed" rule.
- Effort: a. about 10m; b. about 30m; c. about 2h, outside this sprint's
  scope.
- Options:
  - **a. (Recommendation)** Both stay HIGH and the store is not changed.
    The 2026-11-25 checks are recorded in `docs/INTAKE_WORKFLOW.md`. A
    backlog card is written for a resolver that computes both values from
    their sources.
    - Pro: the grade matches what was checked; nothing is written past
      the quote check; the card fixes the root cause later.
    - Con: two HIGH items stay that the quote audit cannot re-check, so
      Task E's "held for every remaining HIGH" is met for 18, not 20.
  - **b.** Both become LOW. Each value is cut to its words with no
    numbers (cyc-22 loses its count), so the quote check passes.
    - Pro: follows the plan's rule.
    - Con: two correct, checked values lose their numbers and are graded
      as unchecked claims; no LOW reason in the store fits a value read
      from code.
  - **c.** Build the resolver in this sprint and store neither value.
    - Pro: the root cause is fixed now.
    - Con: about 2h of work not in the approved plan.
- Applied as recommended (2026-11-28, under "do as recommended"): the
  store is not changed for either item; card F156 is written in
  `docs/ALL_SPRINTS_MASTER_PLAN.md`. One letter overrides it.
- **Answer** (team lead, 2026-11-29): "q8. a Note: the opencyc repository is local and could be found in "D:\Data\Harold\EvidenceBasedDB\GitHubRepos\cyc-archive-docs" or "D:\Data\Harold\EvidenceBasedDB\GitHubRepos\larkc-cyc-engine-source" or "D:\Data\Harold\EvidenceBasedDB\GitHubRepos\opencyc-0.7.0" or "D:\Data\Harold\EvidenceBasedDB\GitHubRepos\opencyc-4.0Linux" or "D:\Data\Harold\EvidenceBasedDB\GitHubRepos\opencyc-4.0W11" or "D:\Data\Harold\github\opencycasanchez75"". The six folders are added to card F156.

## q9. What follows F153's measurement of "held in part"
- Asked: 2026-11-28
- What it is: F153 read 100 of the 4,672 "held in part" HIGH items
  against their papers. 95 are short quotes on a value the paper does
  state (95% interval 89% to 98%). 2 are values that say more than the
  paper (1% to 7%). 3 could not be told. Across the 4,672 that is about
  4,150 to 4,571 short quotes and about 26 to 327 overstated values.
  The plan says this result decides whether a follow-up card is needed.
- What it prevents and/or catches: it catches HIGH items whose stored
  quotes do not show the claim, so a reader cannot check them; and it
  finds the few values that say more than their paper.
- Prevention or control: control.
- Long-term value: every HIGH item carries quotes that hold it, so the
  quote audit can re-check the store at any time.
- Evidence: `docs/INTAKE_WORKFLOW.md` section 84; F152 fixed 18 such
  items this sprint the same way (section 83).
- Extends: F146 (the audit), F152 (the requotes), F153.
- Effort: a. about 15m now to write the card, then about 10 sprints of
  subagent runs at about 470 items a sprint; b. none now; c. about 15m
  now, then about 1 sprint.
- Options:
  - **a. (Recommendation)** One new card: requote the 4,672 by
    subagents in source-pass runs, each result checked by script, a
    value cut or graded LOW where the paper does not hold it, the audit
    re-run on each batch. It runs beside F114, a share each sprint.
    - Pro: every HIGH item ends with quotes that hold it; the
      overstated values are found, not guessed.
    - Con: many sprints of runs and coordinator checks.
  - **b.** No card. "Held in part" stays a known, measured state.
    - Pro: no cost.
    - Con: about 26 to 327 values that say more than their paper stay
      HIGH, mixed among about 4,400 that are right.
  - **c.** A card for the overstated values only: one source pass over
    the 4,672 that classes each item, then fix only the "says more"
    ones; the short quotes stay.
    - Pro: about a tenth of a's work; the real defects are fixed.
    - Con: the short quotes stay, so the audit cannot re-check those
      items later.
- Applied as recommended (2026-11-28, under "do as recommended"): card
  F157 is written in `docs/ALL_SPRINTS_MASTER_PLAN.md`. One letter
  overrides it.
- **Answer** (team lead, 2026-11-29): "q9. a"

## q10. Sprint 18's 30 papers name the wrong reader prompt in the store
- Asked: 2026-11-28
- What it is: `scripts/f117_review.py` picks each read's tag and reader
  prompt from fixed group lists that stop at Sprint 17. Every later group
  fell through to Sprint 15's. So Sprint 18's 28 reviewed groups were
  finalized as "Sprint 15 Task H" reads under
  `manifests/sprint15_f114_reads/READER_PROMPT.md`, and the apply wrote
  that into the update note of about 2,713 records on 2026-11-21 (a
  snapshot as of 2026-11-28). Their reads ran under
  `manifests/sprint18_f114_reads/READER_PROMPT.md`. The values and quotes
  are not affected; the note names the wrong instructions. Sprint 19's
  groups are fixed in the script now, before any of them is finalized.
- What it prevents and/or catches: it prevents a record that cannot say
  where its value came from, the defect this store exists against.
- Prevention or control: control (the fix to the script is the
  prevention).
- Long-term value: a later reader can trace each Sprint 18 assertion to
  the prompt that produced it.
- Evidence: `manifests/sprint13_g_reviews/g511.json` and the 7 other
  Sprint 18 review files checked all carry "Sprint 15 Task H"; a store
  query on 2026-11-28 counted 2,713 records updated 2026-11-21 with that
  tag in their note.
- Extends: F117's review script, Sprint 18 Task D.
- Effort: a. about 45m; b. about 10m; c. about 15m.
- Options:
  - **a. (Recommendation)** A one-time script, after a verified backup,
    adds a dated correction to each affected record's update note naming
    Sprint 18's prompt and tag; the old text stays, as an amendment does.
    The 28 review files get the same correction, and a test fails if a
    reviewed group after Sprint 17 falls through to Sprint 15's tag.
    - Pro: every record names its real prompt; the history stays.
    - Con: about 2,700 rows written, each a note only.
  - **b.** The error is recorded in `docs/INTAKE_WORKFLOW.md` only; the
    store is not changed.
    - Pro: no store write.
    - Con: each record still names the wrong prompt; a reader must know
      to look in the docs.
  - **c.** Only the test and the script fix, with no record of the
    error beyond git.
    - Pro: the least work.
    - Con: the 2,713 notes stay wrong with nothing pointing at them.
- Applied as recommended (2026-11-28, under "do as recommended"): the
  script fix and its test come first; the store correction runs after
  Task D's reads, so it does not overlap the 60-paper apply (one apply
  at a time). One letter overrides it.
- **Answer** (team lead, 2026-11-29): "q10. a"
- Done 2026-11-30: 2,715 record notes, 30 read rows, 28 review files
  (INTAKE_WORKFLOW.md section 82).

## q11. 22 of Task D's 60 papers could not be finalized or applied
- Asked: 2026-11-29
- What it is: Sprint 19 read 22 papers that are one paper of a
  multi-paper ledger group (g160, g161, g193, g251 and others). Their
  briefs were named `<g>-r1`, `<g>-r2`. In the review and apply scripts
  that name already means a re-entry: "read what `<g>`'s review left
  unread". So both scripts required a review of `<g>` and took the
  records from it. Nobody read g160 or g161, so every such group was
  refused ("g160-r1: re-enters what g160 left unread, and g160 has no
  review"), and one bad brief stopped all of them.
- What it prevents and/or catches: it prevents 22 papers read in full
  from never reaching the store, and a later whole read of g160 from
  entering the 2 records its parts already entered.
- Prevention or control: prevention.
- Long-term value: any later sprint can read single papers out of a
  ledger group and apply them.
- Evidence: `scripts/sprint19_f114_local.py` `brief_names`; the error
  from `scripts/f117_build_groups.py` `reentry_briefs`; an in-memory
  finalize of all 60 on 2026-11-28: 27 clean before the fix, 37 after.
- Extends: F125 (re-entry groups), Task D (F114).
- Effort: a. about 1h (done); b. about 3h; c. about 30m.
- Options:
  - **a. (Recommendation)** A part map, `scripts/part_groups.py`, read
    from the committed ranking: each part names its ledger group and
    record. The review builder and the applier both take a part's
    records from it. A part whose record is not in its group, or two
    parts sharing a record, is refused. A later whole read of the group
    leaves out what its parts read. A real re-entry still needs its
    predecessor's review. Tests in `tests/test_part_groups.py`, each
    proven red.
    - Pro: the names stay; nothing already written (reads, items,
      decisions, telemetry) changes.
    - Con: one more rule in two scripts.
  - **b.** Rename the 22 groups so they do not look like re-entries.
    - Pro: no name means two things.
    - Con: about 22 x 6 files to rename; the apply scripts would still
      need a change, since a renamed part is not in the ledger either.
  - **c.** Write a review file for each parent (g160 and so on) that
    leaves the other records unread.
    - Pro: no code change.
    - Con: a review of a group nobody read; the record could not say
      where it came from.
- Applied as recommended (2026-11-29, under "do as recommended"): the
  part map and its tests are in; the same change also stops a re-apply
  re-checking the 18 rows Task E requoted (F136's guard was red). One
  letter overrides it.
- **Answer** (team lead, 2026-11-29): "q11. a"

## q12. 39 stored certainties that Task D's reviews would lower
- Asked: 2026-11-29
- What it is: the reviews of 22 Task D groups would lower 39 stored
  grades: 36 from HIGH to LOW, 3 from MODERATE to LOW. Finalize does not
  write a stored grade change without the team lead's decision; it
  names that decision in each record's history. Most are review papers'
  caveats about other authors' work, cited results, or theorems whose
  proofs take a lemma from another paper; the review prompt grades
  these LOW. The 39, by group (stored to proposed, why in short):
  - g160-r1: dirac3-integer-cost-per-level-line-falsified (MODERATE to
    LOW, measured costs); dirac3-integer-cost-tracks-variables-not-levels
    (measured, the authors' reading of five points).
  - g160-r2: dirac3-fidelity-test-is-near-trivial-on-convex-formulation
    (a proxy sweep, convexity stated); dirac3-matches-exact-optimum-on-
    convex-cvqboost (a measured result).
  - g161-r2: huang-quantum-pca-exponential-advantage-and-dequantization-
    caveat (informal bound, a cited lemma); huang-thm3-learning-quantum-
    processes (its proof takes a cited theorem as its key step).
  - g193-r1: qml-dlp-concept-class-classically-hard and qml-svm-qke-
    learns-dlp-concept-class (proofs use cited lemmas).
  - g251-r1: qml-squeezing-map-linearly-separable (MODERATE to LOW).
  - g251-r2: ccc-state-preparation-cost-caveat (a cited result).
  - g251-r3: qml-pauli-encoding-repetition-degree (three claims, one
    unproved; a split would keep two HIGH).
  - g251-r4: schuld-kernel-training-finds-global-optimum (cited
    representer theorem); schuld-quantum-models-are-kernel-methods (a
    framing claim).
  - g276-r1: dirac3s-dimacs-best-known-33-of-75 (MODERATE to LOW).
  - g677: qml-qbm-clamping-fails-conditionals (mixed claims);
    qml-qbm-gradient-needs-bound (asserted, cited inequality).
  - g690: benedetti-pqc-practical-advantage-open-question (half is
    about other groups' work; a split would keep half HIGH).
  - g693: biamonte-four-fundamental-qml-problems and biamonte-hhl-
    speedup-caveats (caveats about the field).
  - g701: cerezo-barren-plateau-causes, cerezo-no-known-exponential-
    advantage-classical-data, cerezo-noise-undermines-qml-claims (cited
    results, field statements).
  - g713: ciliberto-no-exponential-advantage-conclusion, ciliberto-qlsa-
    caveats-and-classical-rivals, ciliberto-qram-caveats, ciliberto-
    quantum-pac-sample-complexity-equivalent (interpretation, cited).
  - g714: qcnn-log-n-parameters (stated with no derivation).
  - g730: farhi-qaoa-depth-and-classical-preprocessing (no
    construction); farhi-qaoa-p1-3regular-ratio-0p6924 (numerical).
  - g762: hhl-matrix-inversion-bqp-complete-no-big-improvement (hedged
    summary); hhl-runtime-kappa2-logn-over-eps (rests on cited results).
  - g810: mcclean-rpqc-gradient-variance-exp-small (four claims, one
    proved; a split would keep the zero-mean part HIGH).
  - g814: qcl-gradient-by-pi-over-2-shift (textbook, stated not proved,
    F129).
  - g820: qml-exponential-speedup-needs-promise, qml-grover-quadratic-
    speedup-optimal, qml-hhl-input-output-caveats (cited results).
  - g920: phase1-closed-sept-15-jury-review (a news article by the
    challenge's organizer).
  - g940: wang-nibp-cost-concentration-lemma and wang-nibp-gradient-
    vanishes-linear-depth (rest on a cited corollary).
- What it prevents and/or catches: it prevents a stored HIGH that the
  paper does not support from staying HIGH, and a grade from changing
  without the team lead's decision.
- Prevention or control: control.
- Long-term value: a HIGH in the store means the paper itself holds the
  claim.
- Evidence: the full why of each is in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\<group>.pending.json`
  for the 22 groups above.
- Extends: Task D (F114), F129 (the textbook class), the review prompt's
  HIGH bases.
- Effort: a. about 30m; b. about 30m; c. about 2h of your time.
- Options:
  - **a. (Recommendation)** All 39 as the reviews propose. The three
    items a reviewer said could be split (g251-r3, g690, g810) go LOW
    now, and a backlog card is written to split them later.
    - Pro: every grade follows the review prompt's rules, the same
      rules Sprint 18 applied; Task D applies once, now.
    - Con: 39 grades drop; three items lose a HIGH part until the split.
  - **b.** All 39 keep their stored grades; their new values and quotes
    are still written.
    - Pro: no grade drops.
    - Con: 36 HIGHs stay that their own reviews say the paper does not
      support.
  - **c.** You decide each of the 39; I write each answer as its
    settled decision.
    - Pro: each grade is your own call.
    - Con: about 2h; Task D's apply waits for all 39.
- Not applied: finalize writes the team lead's decision into each
  record's history, so this waits for your answer. Task D's apply of all
  60 papers waits on it.
- **Answer** (team lead, 2026-11-29): "q12. for all the 39 that were high, move them to MODERATE. Move the MODERATE to LOW". Read as: the 36 stored HIGH go to MODERATE, the 3 stored MODERATE (dirac3-integer-cost-per-level-line-falsified, qml-squeezing-map-linearly-separable, dirac3s-dimacs-best-known-33-of-75) go to LOW. Option a's split card for g251-r3, g690 and g810 is not written, since a was not chosen.

## q13. One of q12's 36 is a vendor's own claim, which the store never grades MODERATE
- Asked: 2026-11-29
- What it is: q12's answer sets the 36 stored HIGH items to MODERATE.
  One of them, `phase1-closed-sept-15-jury-review` (g920), reads "Phase 1
  submissions closed on Sept. 15, after which the jury and enterprise
  partners review proposals and select finalists for the proof-of-concept
  sprint." Its source is a news article by the challenge's organizer.
  The store holds its claim type as "positive", but its Sprint 19 read
  calls it a vendor's own claim. A standing rule writes every vendor's
  own claim LOW (`store/grading.py`, VENDOR_LOW), so the applier refuses
  a MODERATE for it. The other 35 have no such conflict.
- What it prevents and/or catches: it prevents one grade from silently
  differing from your answer, and a standing rule from being bent
  without your decision.
- Prevention or control: control.
- Long-term value: the store's precedent for an organizer's account of
  its own competition stays consistent: 2 stored rows read "Started
  MODERATE: the organiser's own account of its own competition. Not
  upgraded: its counts are not checkable from outside" (Sprint 12).
- Evidence: the g920 item in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\g920.pending.json`;
  the refusal from `scripts/f117_review.py` finalize on 2026-11-29; the 2
  organizer rows from `scripts/sprint12_f103_intake.py`.
- Extends: q12, the vendor rule in `store/grading.py`.
- Effort: a. about 20m; b. about 5m; c. about 5m now, and a second
  apply of g920 later.
- Options:
  - **a. (Recommendation)** MODERATE, as q12 says. Its claim type is
    corrected from the read's "vendor-self-claim" to "positive", as the
    store already holds it, by a new review table (`claim_type_fix`, in
    the shape of `result_type_fix`). The reason names the organizer
    precedent and q12. The vendor rule is not changed.
    - Pro: matches your answer and the Sprint 12 precedent for an
      organizer's account of its own competition.
    - Con: one more review table; a closing date stated by the
      organizer is graded above a vendor's claim about its product.
  - **b.** LOW, under the vendor rule. The reason names q12 and the
    rule.
    - Pro: no exception and no new table.
    - Con: differs from your answer for this one item.
  - **c.** g920 is left out of this apply, and decided later.
    - Pro: the other 59 groups apply now with no exception.
    - Con: Task D is not applied once; g920 waits for a second apply.
- **Answer** (team lead, 2026-11-29): "q13 a".

## q14. 41 stored reasons run "NOT upgraded" into the team lead's grade note with no period
- Asked: 2026-11-30
- What it is: found at Manual Validation step 2. The reason of
  `dirac3s-dimacs-best-known-33-of-75` reads "... NOT upgraded Set LOW,
  the team lead's decision at Sprint 19 (q12), 2026-11-29 ...", two
  sentences run together. `scripts/full_read_apply.py` `certainty()`
  joins the reviewer's LOW reason and the team lead's grade note with a
  space alone. 41 stored records have it: the 39 q12 and q13 items, and
  2 Sprint 15 Manual Validation grades of 2026-11-05
  (`gilfuster-no-experiments`, `giordano-no-hardware-run-scope`). Only
  the text is wrong; every grade is as decided. A code fix, a one-time
  correction script and their tests are written and not committed; the
  store is not yet changed.
- What it prevents and/or catches: it prevents a misread reason on the
  rows that carry your own decisions, and keeps a second apply writing
  nothing (with the code fixed and the store not, a re-apply would
  rewrite these 41 reasons).
- Prevention or control: prevention (the code joins with a period from
  now on, with a test) and control (a live-store test that no stored
  reason has the run-together form).
- Long-term value: every future team-lead grade reads as two clean
  sentences; the store and the applier agree.
- Evidence: your `python scripts/view.py assertion
  dirac3s-dimacs-best-known-33-of-75` output of 2026-11-30; the dry run
  of `scripts/sprint19_settled_period.py`: "41 records".
- Extends: q12, q13; the Sprint 14 Q7 doubled-period correction
  (`scripts/sprint14_q7_doubled_period.py`), whose shape the script
  follows.
- Effort: a. about 20m; b. about 20m; c. about 5m.
- Options:
  - **a. (Recommendation)** Fix all 41. The code joins with a period;
    the script adds the period to the 41 stored reasons after a verified
    backup, with a format-only history note on each; tests, a CHANGELOG
    entry, one commit, then green CI before anything else reaches you.
    - Pro: one rule for every team-lead grade; a re-apply still writes
      nothing.
    - Con: 2 Sprint 15 records change in a Sprint 19 commit.
  - **b.** Fix the 39 Sprint 19 records only; the 2 Sprint 15 records
    keep their text.
    - Pro: Sprint 19 changes only what Sprint 19 wrote.
    - Con: the defect stays in 2 records, and a re-apply of their groups
      would rewrite them.
  - **c.** No fix. The uncommitted code, script and tests are deleted;
    the store keeps the run-together text.
    - Pro: nothing more changes during Manual Validation.
    - Con: 41 reasons, all carrying your decisions, read wrongly.
- **Answer** (team lead, 2026-11-30): "q14. a".

## q15. The paper viewer does not show a paper's reads
- Asked: 2026-11-30
- What it is: found at Manual Validation step 3. `python scripts/view.py
  paper <id> --full` prints a paper's fields and its assertions, but
  not its reads (the `paper_reads` rows: who read it, when, whole or in
  part, and what was not read). For
  `qci-applications-portfolio-optimization-on-dirac-3` the store holds
  4 reads, among them Sprint 19's partial first-pass read that names
  Figures 1 to 4 as not viewed; the viewer shows none of them. Its
  "Checked against source" line is a stored paper field written
  2026-10-15, which the 2026-11-29 apply did not change, so the newest
  check you can see is six weeks old. No script prints reads for the
  team lead; only the applier and reading-list scripts query them.
- What it prevents and/or catches: it prevents a partial read, and what
  it left out, from being invisible to you; it would have made step 3
  checkable as written.
- Prevention or control: control.
- Long-term value: every paper view answers "has this been read in
  full, and if not, what is missing" from the store, computed on each
  view, never stored a second time.
- Evidence: your step 3 output of 2026-11-30 (no read listed); the
  store's 4 `paper_reads` rows for that paper (2026-10-15 subagent,
  2026-10-15 coordinator, 2026-11-29 first pass partial, 2026-11-29
  coordinator); `scripts/view.py` `cmd_paper`, which reads no
  `paper_reads` row.
- Extends: F114 (full reads), ADR-0005 A7 (values computed on every
  view).
- Effort: a. about 30m; b. about 5m; c. about 5m now, plus a card.
- Options:
  - **a. (Recommendation)** The paper view lists every read: date,
    reader, whole or partial, and its detail (what was read and what
    was not). A test, a CHANGELOG entry, one commit and green CI, then
    step 3 is re-run by me and handed back to you with its real output.
    - Pro: you see the partial read and its missing figures in the tool
      you already use; step 3 checks what it says.
    - Con: a viewer change during Manual Validation.
  - **b.** No viewer change. Step 3 is rewritten to check only the
    assertions and the access path, which the viewer does show.
    - Pro: nothing more changes during Manual Validation.
    - Con: you cannot see from any command you run which of the 60
      papers were read in part, or why.
  - **c.** No change this sprint; a backlog card for the viewer.
    - Pro: Sprint 19 closes sooner.
    - Con: as b until the card is done.
- **Answer** (team lead, 2026-11-30): "q15 a".

## i1. Every Manual Validation step is run, and its output matched, before the hand-over
- Asked: 2026-11-30
- What it is: the team lead's retrospective item (2026-11-30: "Please
  suggest an improvement during retrospective"). Each hand-over step's
  command and the exact phrases its "Expect" line promises are stored in
  `docs/sprints/SPRINT_N_VALIDATION.json`. A new script,
  `scripts/validation_steps.py`, runs every command and fails any step
  whose output lacks a promised phrase. The hand-over is sent only after
  it passes, and its steps are written from that file. A Phase 5 line in
  `docs/SPRINT_EXECUTION_WORKFLOW.md` says so.
- What it prevents and/or catches: a step that does not show what it
  promises (Sprint 19 step 3: never run; the viewer printed no read) and
  a defect in a step's output that a reading missed (step 2: "NOT
  upgraded Set LOW", 41 records). Caught at the hand-over, before the
  team lead runs anything.
- Prevention or control: control (it checks each step's output after
  the work is done).
- Long-term value: every hand-over's steps are proven to work as
  written; the team lead's time goes to the product, not to finding the
  steps' errors.
- Evidence: Sprint 19, 2026-11-30: 2 of 4 steps were wrong at the first
  hand-over; fixing them cost two decisions (q14, q15), 3 commits and
  about 3 hours of elapsed time, and a second hand-over.
- Extends: Phase 5 "What Manual Validation is, and is not"
  (`docs/SPRINT_EXECUTION_WORKFLOW.md`); the memory rule written
  2026-11-30.
- Effort: a. about 60m, 3 files and a test; run cost about 10 s once
  per hand-over. b. about 5m; nothing to run. c. about 10m now (a card).
- Options:
  - **a. (Recommendation)** Now: the steps file, the script, its test
    (proven red), the workflow line, and Sprint 19's own 4 steps stored
    and run.
    - Pro: the check runs the commands, so a step cannot be written from
      belief; it starts with Sprint 20's hand-over.
    - Con: a phrase list checks presence, not meaning; a reading of the
      output is still needed.
  - **b.** A workflow line and the memory rule only.
    - Pro: 5 minutes.
    - Con: a rule in a document decays; the memory rule alone did not
      stop step 3 (the earlier rule already required error-free steps).
  - **c.** A backlog card for a later sprint.
    - Pro: Sprint 19 closes sooner.
    - Con: Sprint 20's hand-over goes out unchecked.

## i2. A question asked in prose, or above the status footer, is blocked
- Asked: 2026-11-30
- What it is: the Stop hook
  (`.claude/hooks/block_procedural_question_stop.py`) blocks, from
  Sprint 19 on and in every phase, a message whose last paragraph asks
  the team lead to choose in prose ("tell me how to continue", "shall
  I", "do you want", a final "?") with no stored q or i item. It also
  skips a final status-footer paragraph when it looks for the last
  paragraph; today the footer hides any question above it, in this
  check and in the Phase 4 auto-advance check.
- What it prevents and/or catches: a decision asked in prose, which
  cannot be answered with an item and a letter (2026-11-30: "Tell me
  how to continue. For example: ..."; the team lead: "Is there a
  question, decision or improvement you are trying to ask? how should
  you ask it?").
- Prevention or control: control (the hook blocks the reply before it
  is sent).
- Long-term value: every question reaches the team lead in the i1/q1
  shape, stored first; the Phase 4 window check works on messages that
  end with the footer, as every milestone message does.
- Evidence: once in Sprint 19 (2026-11-30, about 10 minutes to redo);
  the footer gap found while checking it: a footer as the last
  paragraph leaves `_tail` with only the footer to read.
- Extends: F151, F158; the Phase 4 auto-advance check (F15).
- Effort: a. about 30m, the hook and its tests; run cost under 0.1 s
  per stop. b. about 15m. c. 0.
- Options:
  - **a. (Recommendation)** Now: both changes, tests proven red.
    - Pro: closes the prose path and the footer gap together.
    - Con: a final "?" in quoted text is blocked too; quote it in a code
      block or move it.
  - **b.** Now: the footer gap only.
    - Pro: smaller.
    - Con: a prose decision still passes outside Phase 4.
  - **c.** Skip, track.
    - Pro: nothing changes.
    - Con: both gaps stay.

## i3. No file changes while the commit gate runs
- Asked: 2026-11-30
- What it is: on 2026-11-30 the decisions file was edited while
  `run_suite.py --changed` ran; the gate marked the run INVALID and it
  was run again.
- What it prevents and/or catches: a gate run lost to its own guard.
- Prevention or control: prevention.
- Long-term value: small; the guard already catches it.
- Evidence: once in Sprint 19 (about 14 minutes lost); once before
  (the Phase 5 recorded run, 2026-11-30).
- Extends: `scripts/run_suite.py`'s still-tree check.
- Effort: a. 0; b. about 10m (a Phase 4 line).
- Options:
  - **a. (Recommendation)** Skip, track: the guard catches it, and the
    cost is a rerun.
    - Pro: no new rule.
    - Con: a third time costs another rerun.
  - **b.** A workflow line: edit nothing while a gate runs.
    - Pro: written down.
    - Con: a document rule the guard already enforces.

## i4. "Checked against source" is a stored copy of what the reads already say
- Asked: 2026-11-30
- What it is: a backlog card, F159. The paper field
  `checked_against_source` is written once and not updated by later
  reads, so it shows 2026-10-15 for a paper read again on 2026-11-29.
  The `paper_reads` rows hold the same facts, current. F159 decides
  whether the field is computed from the reads, or kept only as the
  first check's record and labeled so.
- What it prevents and/or catches: a stale date shown as a paper's
  latest check (seen at Manual Validation step 3).
- Prevention or control: prevention (one source for the fact).
- Long-term value: the store's rule that a determinate fact is
  computed, never stored, holds for read history too.
- Evidence: Sprint 19 step 3 (2026-11-30); q15 made the reads visible,
  so the two now disagree on screen.
- Extends: ADR-0005 section 2 (`checked_against_source`), ADR-0005 A7,
  q15.
- Effort: a. about 10m now (the card); the work about 90m, a schema
  question and the 2,373 paper rows.
- Options:
  - **a. (Recommendation)** Card F159, priority 40, a Sprint 20
    candidate.
    - Pro: sized and decided in refinement, with its ADR question.
    - Con: the stale line stays on screen until then.
  - **b.** Skip, track.
    - Pro: nothing to do.
    - Con: two answers to one question on every paper view.
