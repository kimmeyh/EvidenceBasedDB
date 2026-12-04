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
