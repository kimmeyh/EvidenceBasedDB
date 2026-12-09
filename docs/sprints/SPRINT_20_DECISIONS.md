# Sprint 20 Decisions

Every question (q) and improvement (i) of Sprint 20, stored in full (F151,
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

## q1. How a paper's "Checked against source" line is kept current (F159)
- Asked: 2026-12-01 (Sprint 20 Phase 1.4, backlog refinement)
- What it is: a paper's "Checked against source" date is written once at
  intake and never updated, so it can be older than the paper's newest
  read. F159's card says to decide in refinement how the line agrees with
  the reads.
- What it prevents and/or catches: it prevents a paper view or export that
  shows a check date older than the newest check, so a reader thinks a
  paper was last checked months before it was.
- Prevention or control: prevention.
- Long-term value: one answer to "when was this paper last checked", for
  every paper, after every future read.
- Evidence: Sprint 19 Manual Validation step 3 (snapshot as of
  2026-11-30): `qci-applications-portfolio-optimization-on-dirac-3` showed
  "Checked against source: 2026-10-15" while its reads include a
  coordinator check on 2026-11-29.
- Extends: ADR-0005 A7 (determinate facts computed, not stored); F159.
- Effort: a. about 90m, 3 files (view, export, a test) and a dated
  ADR-0005 amendment; no run cost. b. about 90m, every applier and a test;
  a store write on every apply.
- Options:
  - **a. (Recommendation)** The view and the export compute the line from
    the paper's newest coordinator read. The stored field stays as the
    intake record and is labeled "at intake".
    - Pro: the date can never go stale; no schema change; it follows the
      CLAUDE.md rule that a determinate fact is computed.
    - Con: an ADR-0005 amendment is needed to say the field is the intake
      date only.
  - **b.** Every apply that writes a coordinator read also updates the
    stored field.
    - Pro: the stored field alone is current; no ADR change.
    - Con: every applier must remember it; one that does not makes the
      field stale again; it stores a copy of a fact the reads hold.
  - **c.** Skip F159 this sprint and track it.
    - Pro: no effort now.
    - Con: the stale date stays on every paper read since intake.
- **Answer** (team lead, 2026-12-01): "q1. a"

## q2. What happens to the 173 GitHub repository records still at "seen"
- Asked: 2026-12-01 (Sprint 20 Phase 1.4, after the team lead asked what
  F57 left to do)
- What it is: 173 GitHub repository records are at `seen`. F57's card
  said a later release "decides how a GitHub repository is read for
  claims, or that it is refused with a reason", and no release did.
  F57's card is now removed (Sprint 19 q7 = a), so no card holds them.
  161 of them say "released with" a named paper; 12 are other code
  repositories (Cycorp archives, MerLin, a Common Lisp port, blog
  companions).
- What it prevents and/or catches: it prevents 173 records staying at
  `seen` forever with no card and no reason, so the count of unread
  records never reaches its true end.
- Prevention or control: prevention.
- Long-term value: every record at `seen` has a card or a stated reason;
  F114's "new seen papers" step stays clean.
- Evidence: snapshot as of 2026-12-01: 520 records at `seen`; 330 are in
  F114's ledger; 17 papers have their reasons (withdrawn, retracted, books,
  F90); the 173 repositories have none.
- Extends: F57's open note (2026-10-25, fresh-eyes review of e621771);
  Sprint 19 q7 = a.
- Effort: a. about 30m, one store write with a verified backup, once.
  b. about 2m to 5m a repository, about 173 repositories, over several
  sprints. c. none now.
- Options:
  - **a. (Recommendation)** Card it (F162, about 30m): each of the 161
    "released with" records gets the reason "a code repository; its
    claims are read from its paper", with its paper named. The 12 others
    are listed for you to decide one by one.
    - Pro: every record gets a reason in about 30 minutes; the claims
      still come from the papers, which F114 reads in full.
    - Con: a claim found only in a README (not in the paper) is not read.
  - **b.** Card a reading item: read each repository's README and docs
    for claims, in F114's ranking.
    - Pro: catches claims that are only in the code's documentation.
    - Con: about 6 to 14 hours of reads for mostly duplicate claims.
  - **c.** Leave them at `seen` and track them.
    - Pro: no effort now.
    - Con: 173 records with no card and no reason.
- **Answer** (team lead, 2026-12-01): "q2. a". F162 is carded; it is not
  in Sprint 20's selected scope.

## q3. The 8 QCi web pages at the top of the reading list, whose figures are remote images
- Asked: 2026-12-01 (the Sprint 20 plan)
- What it is: the reading list's top 8 are QCi web pages read in part. 4
  were read in Sprint 19 and stayed partial because their figures are
  images on QCi's site, not in the saved HTML. They rank first (Dirac
  context), so every release takes them first and reads them in part
  again.
- What it prevents and/or catches: it prevents the same 8 pages taking 8
  of each sprint's 60 places and staying partial every time.
- Prevention or control: prevention.
- Long-term value: the list's top always holds papers that can be read in
  full.
- Evidence: snapshot as of 2026-12-01: `python scripts/reading_list.py`
  ranks the 8 first, all "read in part", each with its saved HTML in
  `D:\Data\Harold\EvidenceBasedDB\References\QCi-site\` or
  `References\`. Sprint 19: 56 full reads, 4 partial, the 4 being these.
- Extends: F114's order (Sprint 19 q5 = b) and the full-read rule
  (2026-10-25).
- Effort: a. about 30m: the images fetched once from QCi's public pages
  (a few dozen requests), saved beside each HTML outside the repository,
  and the 8 read in full inside the 60. b. about 15m, once: a rule in
  `reading_list.py` and its test. c. none.
- Options:
  - **a. (Recommendation)** Fetch each page's figures once, save them
    beside its HTML, and read the 8 in full as the first 8 of the 60.
    - Pro: the 8 Dirac pages, the store's most relevant context, are read
      in full; the list's top is then clear.
    - Con: about 30m more; 52 `qml` papers instead of 60 this sprint.
  - **b.** Record the 8 as read as far as the saved copy allows (the
    figures named as not read, with why), and take them off the list.
    - Pro: 60 `qml` papers read; about 15m.
    - Con: the figures' content never enters the store.
  - **c.** Skip the 8 this sprint and take the next 60.
    - Pro: no effort now.
    - Con: the 8 stay first and the question returns next sprint.
- **Answer** (team lead, 2026-12-04): "q3. a - please also update future
  reading of web pages to include capturing and reading (as best possible)
  the images". The second part is a standing rule from this date: every
  web page read is read with its images, which the coordinator saves
  before the read (INTAKE_WORKFLOW.md section 85; Task A builds the
  reader prompt and its test).

## q4. How F154's semantic screen gets its embeddings
- Asked: 2026-12-01 (the Sprint 20 plan)
- What it is: F154 compares assertions by meaning, which needs a text
  embedding model. None is installed: the Python at `C:\python312` has
  numpy only (no sentence-transformers, torch or fastembed), and no
  embedding model is in the local model cache. The machine has an RTX
  4070 laptop GPU (8 GB).
- What it prevents and/or catches: it prevents F154 starting on a tool
  that is not there (the capability pre-flight), and an install that
  changes the global Python every other script uses.
- Prevention or control: prevention.
- Long-term value: one local, free screen that every later map run uses.
- Evidence: checked 2026-12-01: `importlib.util.find_spec` finds none of
  the libraries; `~/.cache/huggingface/hub` holds only speech and image
  models. The store holds 43,404 assertions (snapshot as of 2026-11-30).
- Extends: F154's card ("a local embedding model, no API spend unless the
  team lead decides one").
- Effort: a. about 10m to set up, about 150 MB on disk, the embedding of
  every assertion in minutes on the CPU; once. b. about 20m to set up,
  about 3 GB on disk, faster on the GPU; once. c. no install, but about
  several hundred agent minutes per map run.
- Options:
  - **a. (Recommendation)** fastembed (ONNX, no torch) with the
    `BAAI/bge-small-en-v1.5` model, in its own virtual environment outside
    the repository (`D:\Data\Harold\EvidenceBasedDB\work\f154\venv`). The
    first step is a 5-minute spike that embeds 100 assertions.
    - Pro: small, local, free; the global Python and the repository's
      dependencies do not change.
    - Con: a small model; if recall on the 24 is poor, a larger model is
      a later step.
  - **b.** sentence-transformers with CUDA torch on the GPU, in the same
    kind of separate environment, with a larger model.
    - Pro: larger models and faster runs.
    - Con: about 3 GB; a CUDA install can fail on a driver mismatch.
  - **c.** No embeddings: Claude Code subagents propose related pairs
    inside each context.
    - Pro: nothing installed.
    - Con: it is not a screen; its recall cannot be tuned, and every run
      costs agent time.
- Changed since asked (2026-12-04): the team lead asked "can't claude Code
  do the genai analysis needed and then store the 'assertions by meaning'
  in the DB?". The answer: yes, for the judging, and option a already
  uses it there; no, for the first cut, at this store's size.
  - Claude Code judges meaning well. In option a it does that judging: for
    each pair the screen finds, a subagent reads both assertions and
    decides "supports", "contradicts" or "unrelated", and that decision is
    stored.
  - The first cut is the problem. 43,404 assertions make about 942
    million pairs. No agent can read them all. A screen finds the few
    thousand pairs worth reading; embeddings do that in minutes, free.
  - Under the amended rule (ADR-0004 A11, 2026-12-04) the embeddings are
    computed once and stored with the model's name and each assertion's
    text hash; only new or changed assertions are embedded again.
  - A new option d does what the question asks without embeddings:
  - **d.** Claude Code subagents give each assertion a short "meaning
    key" (what it is about, which quantity, under which condition) from a
    fixed list, stored in the store with how it was computed. Assertions
    that share a key are the pairs a subagent then judges.
    - Pro: nothing installed; each key is readable and can be checked by
      eye.
    - Con: about 40 to 70 agent hours once ([no-history]: about 100
      assertions a run), more than F154's 180m timebox, so F154 becomes
      a multi-sprint item; keys drift between subagents unless the list
      is fixed first; a new store field needs an ADR-0004 amendment.
  - The recommendation stays a.
- Changed since asked (2026-12-04): option a's 5-minute spike was run
  while the question was open, outside the repository and with the store
  read only. fastembed 0.9.1 installed in
  `D:\Data\Harold\EvidenceBasedDB\work\f154\venv` (185 MB, the global
  Python unchanged). The model loaded in 9.3 seconds; 100 assertions
  embedded in 1.7 seconds on the CPU, so all 43,404 take about 13
  minutes. The closest pair among the 100 (similarity 0.902) was two
  Abbas assertions that link a barren plateau to the Fisher matrix trace,
  a real relation. Recall on the 24 known relations is not measured yet;
  that is Task E's first step after the answer.
- **Answer** (team lead, 2026-12-04): "q4 a"

## q5. Where F156's resolvers are recorded
- Asked: 2026-12-01 (the Sprint 20 plan)
- What it is: F156's card says "the record holds the resolver, not a
  copy". The store has no field for a resolver today: resolvers are
  functions in `store/resolvers.py` (for example
  `consumer_amendment_count`), not linked to a record.
- What it prevents and/or catches: it prevents a stored value drifting
  from its source, and a schema change made without its ADR amendment.
- Prevention or control: prevention.
- Long-term value: each later value read from code or data joins the
  same mechanism.
- Evidence: `store/resolvers.py` and `store/schema.sql` read 2026-12-01.
  The two values: 13 scaling factors in
  `D:\Data\Harold\EvidenceBasedDB\GitHubRepos\larkc-cyc-engine-source\cycl\inference\harness\inference_strategic_heuristics.java`;
  22 HLPredicate instances in
  `D:\Data\Harold\EvidenceBasedDB\work\f152\opencyc\opencyc-latest.owl.gz`
  (downloaded 2026-11-25; the local clone `opencycasanchez75` does not
  hold it).
- Extends: CLAUDE.md "Determinate facts are COMPUTED, never stored";
  `store/resolvers.py`.
- Effort: a. about 120m, 2 files and a test; no schema change. b. about
  180m, a schema change, a migration and an ADR-0004 amendment.
- Options:
  - **a. (Recommendation)** A table in `store/resolvers.py` maps each
    assertion id to its resolver. The view shows the value as "computed
    from <file>"; a test fails when a stored value differs from its
    resolver; F146's audit skips these ids with that reason. The OWL
    archive moves from `work\f152\` to
    `D:\Data\Harold\EvidenceBasedDB\GitHubRepos\opencyc-owl\`, a stable
    place, with its SHA-256 recorded.
    - Pro: no schema change; the same pattern the store's other
      resolvers use.
    - Con: the link is in code, not in the record.
  - **b.** A `resolver` field on the record, with a schema change and an
    ADR-0004 amendment.
    - Pro: the record itself names its resolver.
    - Con: about 60m more and a migration, for 2 records today.
- Changed since asked (2026-12-04): the rule this entry rests on was
  amended at the team lead's direction ("we computed them, then they can
  be stored and not re-computed every time unless we determine it needs
  to be re-computed based on some evidence"). CLAUDE.md, README.md,
  ADR-0004 A11 and ADR-0005 A12 now say: a determinate fact is computed by
  a resolver and may be stored, with the resolver, the source, the
  source's fingerprint (a SHA-256) and the date computed; it is computed
  again only on evidence. F156's card line "the record holds the
  resolver, not a copy" therefore no longer binds. What changes in each
  option:
  - a. The 2 values stay stored as they are. The table in
    `store/resolvers.py` names each one's resolver, source file and the
    file's SHA-256 from the day it was computed. The test compares the
    SHA-256 first and computes the value again only when it differs, then
    fails if the value differs. The view shows "computed from <file> on
    <date>". Effort unchanged, about 120m.
  - b. Unchanged, except the field would also hold the fingerprint and
    date. Effort unchanged, about 180m.
  - The recommendation stays a: the four things the amended rule needs
    fit in one table row per value, with no schema change.
- **Answer** (team lead, 2026-12-04): "q5. a"

## q6. Whether F154's meaning-based screen feeds an agreement-map run
- Asked: 2026-12-04 (Sprint 20 Task E, after recall and precision were
  measured)
- What it is: F154's card says "the map runs only if recall is useful"
  and does not define useful. The screen is built and measured; this is
  the choice of whether, and at what size, subagents judge its pairs.
- What it prevents and/or catches: it prevents spending many subagent
  hours on pairs that are mostly unrelated, and it prevents dropping a
  screen that does find real relations.
- Prevention or control: control (a measured gate before a run).
- Long-term value: the map finds agreement and conflict across papers
  that word one finding differently; F154 is the first screen that finds
  any of the store's known relations.
- Evidence: a snapshot as of 2026-12-04; 43,404 assertions embedded with
  `BAAI/bge-small-en-v1.5`; `scripts/sprint20_f154_screen.py`.
  - Recall on the 24 known relations between two papers: 5 of 24 (95%
    interval 9% to 40%) at each assertion's nearest neighbor; 12 of 24 in
    the nearest 50. Sprint 18's word-overlap screen found 0 of 24.
  - The cost: each assertion's nearest neighbor alone gives 39,349
    distinct pairs to judge. Sprint 18's map judged 490.
  - A smaller set: 1,694 pairs at a cosine of 0.9 or more (116 at 0.95).
    It holds only 2 of the 24 known relations, both QCi's Dirac-3 against
    Dirac-3S (one vendor under two records). The other known relations
    sit at cosines of 0.56 to 0.76, among more than a million pairs: they
    link related claims on one topic, not restatements.
  - Precision, the coordinator's reading of 30 pairs drawn by a fixed
    rule: at the nearest neighbor, 7 of 30 related (12% to 41%); at a
    cosine of 0.9 or more, 19 of 30 related (46% to 78%), about 8 of them
    from independent papers and the rest one work under two records, a
    citation, or boilerplate (two "data on request" sentences).
  - A grade changes only on a "supports" pair whose two sides are
    independent and each rest on an experiment or a proof (q12 rule,
    Sprint 18); most pairs at 0.9 or more are definitions, claims or
    restatements, so few upgrades are likely.
- Extends: F154; F146's map (`scripts/f146_checks.py map`); the q12 rule;
  `docs/INTAKE_WORKFLOW.md` sections 81 and 88.
- Effort: a. about 17 runs of 100 pairs, about 75 to 100 subagent
  minutes on the subscription, about 60m of coordinator checking, and an
  ADR-0004 amendment before any grade change. b. about 30m: the record,
  the card and a follow-up card. c. about 394 runs, about 28 subagent
  hours and 50 million subagent tokens.
- Options:
  - **a.** Run the map on the 1,694 pairs at a cosine of 0.9 or more,
    this sprint.
    - Pro: about 1,000 related pairs judged, about 400 of them between
      independent papers; any contradiction among them surfaces.
    - Con: it finds 2 of the 24 known relations; most pairs restate one
      work; it adds about 100 subagent minutes to the sprint; few grade
      changes expected.
  - **b. (Recommendation)** No map run this sprint. Record the measures,
    close F154 as measured, and card a follow-up: rerank each
    assertion's nearest 20 (12 of 24 known relations are there) with a
    stronger judge before any map.
    - Pro: no subagent time spent on a screen that misses most known
      relations; the follow-up targets the gap the measures show.
    - Con: no map results this sprint; the 1,694 pairs wait.
  - **c.** Run the map on all 39,349 nearest-neighbor pairs.
    - Pro: the widest coverage the screen gives.
    - Con: about 28 subagent hours for about 23% related pairs and 5 of
      24 known relations.
- **Answer** (team lead, 2026-12-08): "b for next sprint also card c - can
  c be reduced if b runs first? or should we run b and c or should we run c
  first, then determine a follow-up to replace b?" The question is q15.
- Changed since asked (2026-12-08): option b says the nearest 20 hold 12
  of the 24 known relations. From the saved 2026-12-04 neighbor lists
  (before the F114 apply), the nearest 20 hold 11 of 24 (752,010 pairs),
  and the nearest 50 hold 12 of 24; with only assertions sharing a context,
  the nearest 20 hold 13 of 24 (745,070 pairs). The vectors are stale since
  the apply, so the next run embeds again first.

## q7. The 6 F157 values that say more than their papers
- Asked: 2026-12-04 (Sprint 20 Task D, after the batch of 470 was applied)
- What it is: F157 checked 470 HIGH assertions whose quotes held only
  part of their values. 459 were "quotes too short" and are requoted
  (applied 2026-12-04, verified backup
  `evidence-20261204T194421664978-sprint20-sprint-20-f157-requotes.db`). 6
  real items say more than their papers. Each reader proposed a cut
  value that the paper holds. The 6, with what the paper does not hold:
  - `f114-calibrated-plugin-misses-known-ceiling`: the closing
    "Compare f108-... (a different model and fitting set; not linked,
    ADR-0004 A8 (b))" pointer is not in the source document.
  - `gqa-local-decoupling-condition`: Appendix C.2.a says the property
    "allows" efficient learning; the value says learning "needs" it.
  - `gr-sequential-learning-50`: the paper says "usually less than 50";
    the value drops "usually".
  - `park-qmp-future-work`: the paper does not leave systematic
    qubit-mapping algorithms to the authors' future work (it cites them
    as studied elsewhere).
  - `qil-small-scale-limit`: the paper never says the simulated circuits
    are "small".
  - `uavqd-operator-pool`: Section 3.2 gives the six-qubit pool for the
    FMO example only; the Dicke section names "operator pool P2" without
    its contents.
- What it prevents and/or catches: it prevents 6 HIGH assertions saying
  something their papers do not say.
- Prevention or control: control.
- Long-term value: every HIGH value in the batch is held by its paper.
- Evidence: `python scripts/sprint20_f157_requotes.py report`, snapshot as
  of 2026-12-04: 470 items; 459 quotes too short, 6 value says more, 4
  quotes hold it, 1 cannot tell. Each cut value is in
  `D:\Data\Harold\EvidenceBasedDB\work\f157\out\<run>.json` with the
  passages that hold it.
- Extends: F157; F146's audit; ADR-0004 (a HIGH value is held by its
  quotes).
- Effort: a. about 20m, one store write with a verified backup. b. about
  10m, one store write. c. none.
- Options:
  - **a. (Recommendation)** Replace each of the 6 values with its cut value
    and its added quotes; each stays HIGH.
    - Pro: each value says only what its paper says, and keeps its grade.
    - Con: the 6 values lose detail the paper does not support (that is
      the point).
  - **b.** Keep the 6 values as they are and regrade each LOW.
    - Pro: no value text changes.
    - Con: 6 assertions keep saying more than their papers, now marked
      LOW.
  - **c.** Leave the 6 as they are and track them.
    - Pro: no effort now.
    - Con: 6 HIGH values stay unsupported in part.
- **Answer** (team lead, 2026-12-08): "a"

## q8. The 12 F157 control assertions whose audit answer was wrong
- Asked: 2026-12-04 (Sprint 20 Task D)
- What it is: each F157 run hid 3 controls, stored assertions that
  F146's audit had judged "held" by their quotes (2 of the 3 controls in
  each run, 38 in all). The readers found 12 of the 38 were not held. The coordinator checked each against
  its paper and agreed. 11 are "quotes too short": `cha-multiqubit-single-parameter-scaling`,
  `limit-data-and-code-availability`, `gpsr-full-reconstruction-2r-plus-1`,
  `bowles-entanglement-test-design`, `setup-graphs-and-benchmarks`,
  `hqnn-classical-branch-and-combination`, `paoa-markov-flow-formalism`,
  `def-qml-informal` (borderline: only the qualifier "informal" is
  missing), `step-to-solution-definition`, `qnn-nonlinearity-obstacle`
  and `ghosh-compute-resources`. 1 says more than its paper:
  `cerezo25-no-data-generated` (the value adds "from the literature, with
  no numerical experiments reported"; the cut value is "The authors state
  that no data was generated."). The apply wrote the 459 real items only,
  never the controls.
- What it prevents and/or catches: it prevents 12 assertions that the
  audit wrongly called "held" staying with quotes that do not hold their
  values.
- Prevention or control: control.
- Long-term value: the controls get the same fix as the batch; F146's
  audit is shown to call about 1 in 3 of its "held" controls wrongly
  (12 of 38).
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f157\state.json`, the
  coordinator notes of runs r003 to r019, dated 2026-12-04; each added
  quote passed `require_verbatim`.
- Extends: F157; F146's audit; q7.
- Effort: a. about 20m, one store write with a verified backup. b. about
  10m, a card. c. none.
- Options:
  - **a. (Recommendation)** Apply the 11 requotes, and the cut value for
    `cerezo25-no-data-generated`, as the batch was applied; each stays
    HIGH.
    - Pro: the 12 get the fix their checked answers support.
    - Con: about 20 minutes more before the hand-over.
  - **b.** Card the 12 for a later sprint.
    - Pro: no work now.
    - Con: 12 known gaps stay in the store.
  - **c.** Leave them as they are.
    - Pro: no effort.
    - Con: the same as b, with no card.
- **Answer** (team lead, 2026-12-08): "a"

## q9. Whether a paper's list of open problems in its field is HIGH or LOW
- Asked: 2026-12-04 (Sprint 20 Task A, F114 sign-off)
- What it is: review papers end with open problems of the field ("it
  remains open whether ..."). The reviewers graded these LOW as field
  statements, because the rule for a HIGH "stated limit" is a limit of
  the paper's own work. This sprint applied that to about 20 items: 9 in
  g289-r1 (Zhang 2025), and others in g209-r1, g806, g284-r1 and g166-r1.
- What it prevents and/or catches: it prevents two graders grading the
  same kind of sentence differently.
- Prevention or control: prevention.
- Long-term value: one rule for every later review paper.
- Evidence: the review files `manifests/sprint13_g_reviews/g289-r1.json`,
  `g209-r1.json`, `g806.json`, `g284-r1.json` and `g166-r1.json`
  (finalized 2026-12-04); `manifests/sprint20_f114_reads/REVIEW_PROMPT.md`.
- Extends: the REVIEW_PROMPT grading bases; F129.
- Effort: a. none. b. about 60m: the prompt, its test, and the about 20
  items regraded.
- Options:
  - **a. (Recommendation)** Keep the rule: a field's open problems are
    LOW field statements; only limits of the paper's own work are HIGH.
    - Pro: HIGH keeps meaning "the paper settles this"; no rework.
    - Con: a reliable fact ("this review lists X as open") is graded LOW.
  - **b.** A new HIGH basis, "stated open problem", for a value worded
    "the authors list X as open".
    - Pro: those facts are HIGH.
    - Con: almost any sentence can be made HIGH by wording it as "the
      authors state"; about 60m of rework.
- **Answer** (team lead, 2026-12-08): "s"
- Applied as recommended (2026-12-08, under "do as recommended"): "s" is
  not an option; it is read as "a", the key beside it and the
  Recommendation. Option a changes nothing (the rule stays), so one letter
  overrides it.

## q10. 10 stored HIGH assertions that F114's reviewers would regrade LOW
- Asked: 2026-12-04 (Sprint 20 Task A, F114 sign-off)
- What it is: a full read and its review found 10 stored HIGH assertions
  whose support is weaker than HIGH. Only the team lead changes a stored
  grade. Each, with the reviewer's reason:
  - g195-r1 `carleman-quadratic-ode-exponential-improvement-in-T`: the
    proof of Theorem 1 takes the solver cost from Theorem 5 of a cited
    paper [18]; the "exponential improvement" is the authors' reading of
    a cited result [39].
  - g237-r1 `ragone-variance-inverse-dla-dimension`: Theorem 1 gives the
    variance only for simple algebras, with purities that depend on the
    algebra; "inversely proportional to dim(g)" and "proves the
    conjecture of Ref. [17]" are the authors' reading.
  - g248-r1 `sn-equivariant-qnn-guarantees`: the abstract's summary drops
    the conditions the body carries (the 2-design depth, the dataset
    condition) and rests on cited steps.
  - g248-r1 `sn-equivariant-qnn-poly-overparam`: Theorem 3's proof uses
    Lemma 3 from Refs [92] and [139] and the criterion of Ref [32].
  - g251-r5 `schuld-circuit-design`: "computes the distance between data
    points in quantum parallel" is the authors' description, shown by
    informal equations; the circuit structure is the paper's own.
  - g265-r1 `tang-input-assumption`: the stored value adds "only", which
    the abstract does not say.
  - g265-r1 `tang-no-exponential-speedup`: Theorem 1's proof relies on
    FKV04 steps; "no exponential speedup" is the authors' consequence.
  - g279-r1 `qperceptron-margin-scaling`: rests on Theorem 3, which
    depends on an informal Theorem 2 and on Lemma 2 from [5].
  - g279-r1 `qperceptron-sublinear-in-data-points`: rests on Theorem 1,
    whose bound uses Novikoff's theorem and Lemma 2 from [5].
  - g833 `ortiz-2design-visible-observables-near-maximally-mixed`: the
    proof of Proposition 2 takes its key step from Theorem 2 of Popescu,
    Short and Winter [20].
- What it prevents and/or catches: it prevents a HIGH on a result whose
  proof rests on another paper's theorem, or on a summary that drops its
  conditions.
- Prevention or control: control.
- Long-term value: stored HIGHs match the rule the reviews use (a proof
  that takes a step from another paper is LOW until that paper is read).
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\<group>.pending.json`
  for each group, written 2026-12-04, with each value and anchor.
- Extends: F114; F129; the REVIEW_PROMPT grading bases.
- Effort: a. none beyond the planned apply. b. none. c. about 5m a reply.
- Options:
  - **a. (Recommendation)** Regrade all 10 LOW, each with its reviewer's
    reason. Name any you want kept HIGH ("q10. a except <id>").
    - Pro: one rule for every grade; the reasons are recorded.
    - Con: 10 fewer HIGHs; some rest on well-known cited results.
  - **b.** Keep all 10 HIGH as stored.
    - Pro: no grade changes.
    - Con: 10 HIGHs rest on steps from papers the store has not read.
  - **c.** Decide each one in a later message.
    - Pro: a decision on each.
    - Con: 10 more answers before the apply.
- **Answer** (team lead, 2026-12-08): "regrade all of them MODERATE". Each
  of the 10 is set MODERATE, its stored value and quotes kept, with the
  reviewer's reason and the decision in its stored reason.

## q11. 2 stored HIGH assertions whose values hold one strong and one weak claim
- Asked: 2026-12-04 (Sprint 20 Task A, F114 sign-off)
- What it is: in each, the first half is a scope statement (HIGH) and the
  second half is the authors' claim (LOW). The reviewer graded the whole
  by the weaker half, which would make it LOW:
  - g237-r2 `gqml-label-invariance-setting`: "they focus on the
    supervised QML problem of classifying labeled quantum data" (scope),
    and "the tools can broadly be used in unsupervised learning,
    reinforcement learning and generative modeling" (a claim the paper
    does not test).
  - g848-r1 `dirac1-gp-results-summary`: "the tutorial ran a QciClient
    job on two graph instances" (scope), and "the returned solutions are
    amenable to NetworkX's drawing method" (the vendor's claim about its
    own demo).
- What it prevents and/or catches: it prevents a HIGH on a value with a
  claim its paper does not support, and it prevents losing the HIGH half.
- Prevention or control: control.
- Long-term value: each value says one thing at one grade.
- Evidence: `escalations\g237-r2.pending.json` and
  `escalations\g848-r1.pending.json` in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\`, 2026-12-04.
- Extends: F114; q10.
- Effort: a. about 20m: 2 values cut to their first halves and 2 new LOW
  assertions added, in the planned apply. b. none.
- Options:
  - **a. (Recommendation)** Split each: the first half stays HIGH on
    scope, and the second half becomes a new LOW assertion with its
    reason.
    - Pro: nothing is lost; each grade fits its claim.
    - Con: about 20 minutes more.
  - **b.** Regrade each whole value LOW.
    - Pro: no new assertions.
    - Con: the HIGH scope fact is recorded as LOW.
- **Answer** (team lead, 2026-12-08): "a". The new LOW assertions are
  `gqml-tools-broader-applicability-claim` and
  `dirac1-gp-networkx-plotting-claim`.

## q12. 4 stored MODERATE assertions that F114's reviewers would regrade LOW
- Asked: 2026-12-04 (Sprint 20 Task A, F114 sign-off)
- What it is: each has a corrected value the reviewer accepted, graded
  LOW:
  - g726 `egger-warm-start-qaoa-inherits-gw-guarantee`: a short
    constructive argument, not a stated theorem; "any depth p" is cited
    to [58].
  - g833 `ortiz-lipschitz-gradient-bound-scales-with-hidden-dimension`:
    Theorem 3's proof follows Popescu, Short and Winter [20] for the
    2-design average.
  - g857 `eqc-direct-package-v2-0-2`: QCi's own documentation describing
    its product (a vendor's own claim is LOW, `store.grading`).
  - g858 `qci-client-package-v5-0-0`: the same, for the qci-client
    package.
- What it prevents and/or catches: it prevents a MODERATE that the rule
  makes LOW.
- Prevention or control: control.
- Long-term value: the same as q10.
- Evidence: `escalations\g726.pending.json`, `g833.pending.json`,
  `g857.pending.json` and `g858.pending.json` in
  `D:\Data\Harold\EvidenceBasedDB\work\f114\review\`, 2026-12-04.
- Extends: F114; q10.
- Effort: a. none beyond the planned apply. b. none.
- Options:
  - **a. (Recommendation)** Regrade all 4 LOW with their corrected values.
    - Pro: the values are corrected and graded by one rule.
    - Con: 4 fewer MODERATEs.
  - **b.** Keep each at MODERATE, with its corrected value.
    - Pro: no grade change.
    - Con: two vendor descriptions stay above the vendor rule.
- **Answer** (team lead, 2026-12-08): "b"
- Changed since asked (2026-12-08): the Con above was wrong. store.grading
  holds a vendor's description of its own product at MODERATE ("Not
  upgraded: a description of the product, not a result"), and that is the
  stored reason of both QCi packages. The reviewer's LOW ruling missed that
  rule. The two are kept MODERATE through it (sign-off
  `vendor_description`), not above it.

## q13. 1 stored MODERATE assertion that its reviewer would regrade HIGH
- Asked: 2026-12-04 (Sprint 20 Task A, F114 sign-off)
- What it is: g783 `killoran-cvqnn-embeds-classical-network`. The
  corrected value carries the conditions the paper states (a full-rank
  weight matrix, idealized position eigenstates, a polynomial activation
  of fixed degree). The reviewer graded it HIGH as the paper's own
  construction, derived in Section III B, Eqs. (18) to (29), pp.6-7. The
  paper has a sign inconsistency in Eq. (28) that does not change the
  construction.
- What it prevents and/or catches: it prevents a construction the paper
  derives itself staying below HIGH.
- Prevention or control: control.
- Long-term value: the same rule as q10, applied upward.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f114\review\escalations\g783.pending.json`,
  2026-12-04.
- Extends: F114; q10.
- Effort: none beyond the planned apply.
- Options:
  - **a. (Recommendation)** Regrade it HIGH on "proved result", with the
    corrected value.
    - Pro: the grade fits a derivation the paper gives in full.
    - Con: the derivation uses textbook Gaussian-optics relations it
      does not prove.
  - **b.** Keep it MODERATE, with the corrected value.
    - Pro: no grade change.
    - Con: a derived construction stays below HIGH.
- **Answer** (team lead, 2026-12-08): "a"

## q14. The 17 F157 requotes that F146's re-check still calls "held in part"
- Asked: 2026-12-04 (Sprint 20 Task D, the planned re-check)
- What it is: F146's audit prompt re-checked the 459 requoted items after
  the apply: 442 held, 17 held in part, 0 not held; all 9 controls right.
  Each of the 17 leaves out one small detail of its value, or its text
  layer is at fault: `angle-dense-local-attack-orthogonalises`,
  `cao26-appendix-b-assumptions`, `cao26-open-systems-purification-loss`,
  `ch4-unconstrained-quadratic-cases` (a negation lost in the text
  layer), `chen2023-software-simulation`, `experiment-setup-8-qubits`,
  `fig3-quantum-solver-is-simulated-annealing` (QC-QUBO in the quote,
  QP-QUBO in the value), `fourier-sym-qpinn-setup`,
  `fraudtransformer-time-id-definitions`, `gerlach-experiment-setup`,
  `giordano-stage2-procedure`, `gong-lemma7-boolean-amplitude`,
  `gong-lemma8-certificate`, `kdm-classifier-setup`,
  `ortiz-2design-visible-observables-near-maximally-mixed` (also in q10),
  `vqe-job-size-limit-and-job-splitting` and
  `xqml-experiment-data-and-model-setup`.
- What it prevents and/or catches: it prevents 17 HIGH values staying
  only part held by their quotes after a pass meant to fix that.
- Prevention or control: control.
- Long-term value: the batch ends fully held, and the rate (17 of 459,
  about 4%) sizes the same step for F157's later batches.
- Evidence: `D:\Data\Harold\EvidenceBasedDB\work\f157\recheck\out\c001.json`
  to `c003.json`, 2026-12-04, each with its why; INTAKE_WORKFLOW.md
  section 87.
- Extends: F157; F146's audit; Sprint 19's F152 re-check, which fixed its
  2 "held in part" the same day.
- Effort: a. about 30m: one Sonnet 5.5 run of 17 under F157's requote
  prompt, the coordinator's check, and one store write with a verified
  backup, before the hand-over. b. about 10m, a line on F157's card.
- Options:
  - **a. (Recommendation)** Requote the 17 now, as Sprint 19 did: each
    gets the passage that holds its missing detail, or its value is cut
    to what the paper holds (a cut is shown at Manual Validation).
    - Pro: the batch ends fully held this sprint.
    - Con: about 30 minutes more before the hand-over.
  - **b.** Add the 17 to F157's next batch.
    - Pro: no work now.
    - Con: 17 HIGHs stay part held until then.
- **Answer** (team lead, 2026-12-08): "a"

## q15. In which order F154's two follow-ups run: the reranker (q6 b) and the full map (q6 c)
- Asked: 2026-12-08 (Sprint 20 Task E, the team lead's question on q6:
  "can c be reduced if b runs first? or should we run b and c or should we
  run c first, then determine a follow-up to replace b?")
- What it is: q6 = b carded a reranker for next sprint, and the team lead
  asked to card c (the map on all 39,349 nearest-neighbor pairs) too. This
  is the order of the two, and whether b's result sizes c.
- What it prevents and/or catches: it prevents about 28 subagent hours
  spent judging pairs that the reranker would then discard or replace.
- Prevention or control: prevention.
- Long-term value: the map judges the pairs most likely to be related, and
  its size is set by a measure, not a guess.
- Evidence: from the saved 2026-12-04 neighbor lists
  (`D:\Data\Harold\EvidenceBasedDB\work\f154\near.json`), computed
  2026-12-08:
  - c's 39,349 pairs are each assertion's single nearest neighbor. They
    hold 5 of the 24 known relations. They are a subset of b's
    candidates.
  - b reranks each assertion's nearest 20: 752,010 pairs that hold 11 of
    the 24 (13 of 24 with only pairs that share a context).
  - A timing spike on 2,000 of those pairs, on this computer's CPU, with
    no store write: `Xenova/ms-marco-MiniLM-L-6-v2` scored 103 pairs a
    second (about 2.0 hours for all 752,010); `BAAI/bge-reranker-base`
    scored 16 a second (about 12.7 hours). Speed only; neither one's
    quality is measured yet.
  - c, if it runs at its full size: about 394 runs, about 28 subagent
    hours and about 50 million subagent tokens (q6).
- Extends: F154, q6, F146's map.
- Effort: a. b next sprint as carded, about 3 to 4 hours with the
  reranker's CPU time and a judged sample of about 300 pairs (3 map runs);
  c's size is set after. b. b as in a, plus c at 39,349 pairs, about 28
  subagent hours more. c. about 28 subagent hours first, then b redesigned.
- Options:
  - **a. (Recommendation)** b first; c is carded to depend on b. b reranks
    each assertion's nearest 20 on the CPU, and a judged sample of about
    300 pairs measures its precision. c then runs only on the pairs above
    the threshold b measures, and its size and go-ahead are decided from
    b's numbers.
    - Pro: c is cut by b's measured threshold, not by a guess; no
      subagent hours spent on c's top-1 set, which holds 5 of the 24.
    - Con: c's size is unknown until b runs; if b keeps the top pair of
      every assertion, c is still about 39,000 pairs.
  - **b.** Run b and c side by side, c at its full 39,349 pairs.
    - Pro: the widest map results soonest.
    - Con: about 28 subagent hours on a set that b's candidates already
      contain and rank again.
  - **c.** c first, at its full size; use its about 9,000 related pairs as
    labels to design what replaces b.
    - Pro: a large labeled set instead of 24 known relations.
    - Con: about 28 subagent hours to get labels that a sample of about
      300 pairs gives for about 3 runs; it judges the screen that misses
      19 of the 24.
- Applied as recommended (2026-12-08, under "do as recommended"): cards
  F165 (b) and F166 (c, depends on F165) are written in
  `docs/ALL_SPRINTS_MASTER_PLAN.md`. One letter overrides it.
- **Answer** (team lead, 2026-12-08): "a"

## q16. Whether to add rules to the "protect-main-and-develop" GitHub ruleset
- Asked: 2026-12-08 (the team lead's question: "I added a github ruleset to
  the repository. Does it make sense? Would you recommend changes?")
- What it is: the ruleset (active, no bypass) covers the default branch,
  `main` and `develop` (the default branch is `develop`, so it is named
  twice, which does no harm). It blocks deleting the branch and force
  pushes. It does not block a direct push, and it does not need CI to pass
  before a merge.
- What it prevents and/or catches: with a pull request required, no
  commit reaches `develop` or `main` except through a pull request; with
  the CI check required, a red CI cannot be merged.
- Prevention or control: prevention.
- Long-term value: the sprint workflow (feature branch, pull request to
  `develop`, then `develop` to `main`) is enforced by GitHub, not only by
  the docs.
- Evidence: `gh api repos/kimmeyh/EvidenceBasedDB/rulesets/29062341`, read
  2026-12-08: rules "deletion" and "non_fast_forward", bypass list empty.
  CI (`.github/workflows/ci.yml`) runs only on pull requests to `develop`
  (the team lead's rule, 2026-10-13), and its check is named "test".
  Things a ruleset cannot do here:
  - Required approvals must stay 0. GitHub does not let an author approve
    their own pull request, so 1 approval would block every merge.
  - A required CI check on `main` would block every `develop` to `main`
    pull request, because CI never runs on those.
  - "Claude never merges" cannot be enforced by a ruleset, because Claude
    uses the team lead's own GitHub login.
- Extends: CLAUDE.md standing rules (all merges are the team lead's);
  `.github/workflows/ci.yml`.
- Effort: a. about 5m in the GitHub settings, by the team lead. b. about
  3m. c. none.
- Options:
  - **a. (Recommendation)** Keep the ruleset. Add "Require a pull request
    before merging" with 0 required approvals. Add a second ruleset for
    `develop` only, with "Require status checks to pass" naming "test".
    - Pro: no direct pushes to either branch; a red CI on a sprint pull
      request cannot be merged.
    - Con: an urgent one-line fix also needs a pull request and a green
      CI (add "Repository admin" to the bypass list if you want an
      override).
  - **b.** Keep the ruleset and add only "Require a pull request before
    merging", 0 approvals.
    - Pro: no direct pushes; nothing depends on CI.
    - Con: a red CI can still be merged.
  - **c.** Keep it as it is.
    - Pro: no change.
    - Con: a direct push to `develop` or `main` is still allowed.
- **Answer** (team lead, 2026-12-08): "I have made the changes I would like
  to keep. Nothing else needs to be done."

## q17. The repository is public, but CLAUDE.md and ADR-0005 say it is private
- Asked: 2026-12-08 (found while reading the ruleset for q16)
- What it is: GitHub reports `kimmeyh/EvidenceBasedDB` as public. Its
  events show it was made public on 2026-09-15. CLAUDE.md says "It is
  private", and ADR-0005 says "private for now" and makes section 5's
  inline-citation rule a hard constraint "while that repository is
  private".
- What it prevents and/or catches: it prevents the docs stating a
  visibility the repository does not have, and a session acting on it.
- Prevention or control: control.
- Long-term value: the docs match the repository; any later change of
  visibility is a recorded decision.
- Evidence: `gh api repos/kimmeyh/EvidenceBasedDB` read 2026-12-08:
  `"visibility": "public"`; the repository's events list one
  "PublicEvent", 2026-09-15T02:46:44Z. No PDF is in git (ADR-0005 section
  3, guarded by tests); the store is outside git.
- Extends: ADR-0005 (dated amendments only), CLAUDE.md.
- Effort: a. about 20m: a dated ADR-0005 amendment and the CLAUDE.md
  line. b. about 5m in the GitHub settings by the team lead; I have not
  checked whether this account's plan enforces rulesets on a private
  repository, so the ruleset of q16 may stop working.
- Options:
  - **a. (Recommendation)** Keep it public and record it: a dated
    ADR-0005 amendment and a corrected CLAUDE.md line. The inline-citation
    rule stays.
    - Pro: the docs match what has been true since 2026-09-15; the
      ruleset keeps working.
    - Con: everything in git stays readable by anyone.
  - **b.** Make it private again, as the docs say.
    - Pro: the docs are right again with no amendment.
    - Con: rulesets on a private repository may need a paid plan
      (not checked).
- **Answer** (team lead, 2026-12-08): "a"
- Changed since asked (2026-12-08): the Evidence said no PDF is in git,
  "guarded by tests". No test guards it: `.gitignore` excludes `*.pdf`
  and `*.db`, and `git ls-files` lists none. ADR-0005 A14 says so.

## i1. A test finds a module CI does not install
- Asked: 2026-12-08
- What it is: a new test, `tests/test_ci_dependencies.py`, reads every
  module-level import in `tests/`, `scripts/` and `store/`. It fails on
  any module that is not in the standard library, not part of this
  repository, and not on CI's `pip install` line in
  `.github/workflows/ci.yml`. It runs locally and on CI.
- What it prevents and/or catches: it catches, at the desk, a test that
  imports a package CI does not install. `tests/test_sprint20_f154_screen.py`
  imported numpy; CI installed pytest alone, and failed on every push
  from 94b38ea to 5f074b6.
- Prevention or control: control (it finds the import after it is
  written, before the push).
- Long-term value: a new dependency cannot turn CI red unseen; the test
  names the package and the files.
- Evidence: 7 pushes, 2026-12-04 16:21 to 2026-12-08 20:29, all red on
  CI for this one cause; found at the Manual Validation hand-over;
  fixed in 9181b63. An import inside a function (fastembed) is not
  checked: it runs only when called.
- Extends: CI's `-m "not live_store"` run; Sprint 9 retrospective I7
  (an unmarked test sees CI's machine locally).
- Effort: a. about 20m, one test file, done; run cost under 1 s per
  gate and per CI run. b. 0.
- Options:
  - **a. (Recommendation)** Now: the test, proven red by taking numpy
    out of ci.yml.
    - Pro: the next missing package fails the gate, not CI four days
      later.
    - Con: it reads module-level imports only.
  - **b.** Skip, track.
    - Pro: nothing to run.
    - Con: the same cause can turn CI red again.

## i2. Every gate's SUITE line names the branch's last CI result
- Asked: 2026-12-08
- What it is: `scripts/run_suite.py` ends its SUITE line with the
  branch's newest completed CI run, from `gh run list`: "CI success on
  9181b63", or "CI FAILURE on 5f074b6: read it with gh run view". When
  gh or the network does not answer it says "CI unknown" and never
  fails the gate.
- What it prevents and/or catches: it catches a red CI at the next
  commit gate. The cause of the four red days was not the import alone:
  nothing read CI between pushes, and the gate line is the line read
  after every commit.
- Prevention or control: control.
- Long-term value: every CI failure, whatever its cause, is seen within
  one commit.
- Evidence: Sprint 20, 7 red pushes unseen (above); Sprint 9, CI red
  from 2026-10-15 to 2026-10-18 (deb726d); Sprint 19, one CI failure (a
  Linux path) found by CI. About 2 s of gh per gate.
- Extends: F150 (`run_suite.py --changed` gates every commit);
  "`gh pr ready` waits for CI green".
- Effort: a. about 25m, the runner and one test, done; run cost about
  2 s per gate. b. about 30m more. c. 0.
- Options:
  - **a. (Recommendation)** Now: the note in the SUITE line, test
    proven red.
    - Pro: seen where every gate is read; never blocks a commit that
      fixes the red.
    - Con: a note, not a stop; it still has to be read.
  - **b.** The gate fails while the branch's last CI run is red.
    - Pro: cannot be missed.
    - Con: blocks the commit that fixes CI unless it is told apart;
      about 30m more.
  - **c.** Skip, track.
    - Pro: nothing changes.
    - Con: a red CI stays unseen until the hand-over.

## i3. A fact in a question's Evidence or Con is checked before it is written
- Asked: 2026-12-08
- What it is: a line in `docs/SPRINT_RETROSPECTIVE.md`, "Presenting
  improvements, questions and decisions": a fact about this repository
  or the store in an Evidence, Pro or Con line is checked by a command
  or a read in the same turn, before the entry is written.
- What it prevents and/or catches: it prevents an entry that asks the
  team lead to decide on a wrong fact. q17's Evidence said tests guard against PDFs in git (none
  do); q12's Con said no rule kept a vendor's description MODERATE (the
  store has one, VENDOR_DESCRIPTIONS).
- Prevention or control: prevention (a better method of writing the
  entry).
- Long-term value: each answer rests on facts that were true when it was
  given.
- Evidence: 2 in Sprint 20, each found after the answer and recorded in
  a "Changed since asked" line; neither changed the decision.
- Extends: CLAUDE.md "Answering Standards" (verify before answering);
  F151's stored entries.
- Effort: a. about 5m, one line; nothing to run. b. 0.
- Options:
  - **a. (Recommendation)** Now: the line.
    - Pro: 5 minutes; applies to the next entry.
    - Con: nothing enforces it.
  - **b.** Skip, track.
    - Pro: no new rule.
    - Con: a third wrong fact may change a decision.
