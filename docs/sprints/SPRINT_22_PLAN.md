# Sprint 22 Plan: New Models, 60 Papers with the 31 Named, One Way to Ask and Answer, and a Whole-Backlog Refinement

**Dates**: from 2027-01-01. **Branch**: `feature/20261229_Sprint_22` (cut
at the Phase 6.6 carry-forward from Sprint 21's branch, 2026-12-29, after
PR #206 merged to develop and PR #213 to main; tagged `sprint-21`).
**Scope** (DEFINED, team lead, 2027-01-01, Phase 1.4): F174 and F175 (the
two process items carded from the team lead's files), F173 (the F39
release), F172, F170, F169, F114 (60 papers, the 31 named counted inside),
F160 (share 2), F157 (batch 3) and F171. The two process items came under
"Minor function updates that need to be added to the backlog and target
for next sprint"; they are read as Sprint 22 scope, because the message
starts "Sprint 22 Scope should include the below items". Not selected:
F166, F161, F162. F138 and F90 stay on HOLD.

**Decisions**: `docs/sprints/SPRINT_22_DECISIONS.md`, made when the first
item is asked. No plan question is open: the exceptions to the team
lead's two files (below) are proposed for approval with this plan.

**Issues**: created at approval, one per task. **PR**: draft, created
with this plan.

## Objective

Verify the models the readers use (F173). Read 60 papers in full: the 31
the team lead named (F172, F170, F169) and 29 from the ranked list
(F114), after a second share of citation counts reorders it (F160).
Requote a third batch of "held in part" HIGH items (F157). Build one tool
for Manual Validation regrades (F171). Put in place one method for
questions, Decisions, Improvements and Requests (F174), and a refinement
that shows the whole backlog in one display (F175), each from the team
lead's file with the exceptions below.

## Tasks

Est is coordinator time for the judgment steps. Sprint 21's `## Actuals`:
about 984 minutes estimated; approval 2026-12-12 21:39 to the hand-over
2026-12-13 08:19, with the reads in the background. Sprint 21 planned
intake at 5m a new paper and review and sign-off at 2.4m a paper; Sprint
16's reads ran at 0.99 agent minutes per page. The slate's 17m a paper
(F169, F170) counted reading time as coordinator time; C and D below are
rebuilt from the step types, and the reading is in Runtime. Each task
that changes `store/`, `scripts/` or a hook carries one fresh-eyes review
and fix cycle. Runtime is separate, with its dominant term.

| # | Task | Est | Runtime (dominant term) | Owner |
|---|---|---|---|---|
| A | **F173, the F39 release for Sprint 22.** (1) Anthropic's models page and pricing page read that day: each model's id, release date, price, context, maximum output and retirement date. (2) What changed since the last release (the file names claude-opus-5-5, claude-sonnet-5-5, claude-haiku-5-5, claude-fable-5-1; this environment lists Opus 5.6, Sonnet 5.6 and Fable 5.2, unverified until read). (3) The `learning_log` outcomes since the last release. (4) Tiers, task patterns and the SPRINT_PLANNING.md role table updated, each change naming its evidence. (5) The test changed and proven red by injection. Done first, so the readers and reviewers run on verified tiers | 30m | page reads, minutes | Claude, top tier |
| B | **F160, share 2 of the papers with no citation count.** 15 papers on the list have no count (2026-12-13). The share is the next 5 in `reading_list.py` order (15 over the card's 3 remaining sprints): each abstract read from the local copy or landing page (read only); the count from a named source (OpenAlex by DOI first, as share 1), or a recorded reason none exists; both saved in `manifests/sprint19_reading_ranking.json` with source and date, never in the store. Done before D's selection, so the 29 come from the updated order | 25m | a few page reads, minutes | Claude, top tier |
| C | **F172, F170 and F169: enter the 31 named papers and 5 other sources.** (1) 30 new papers entered through `scripts/intake.py` from a free copy, each fetched once (F172: arXiv:2611.09822; F170: the 20 arXiv papers on its card; F169: the 9 on its card). g738 (flores-garrigos-2026, F170) is already stored with a local copy and needs no intake. (2) 5 other sources: the DeepMind blog post (reference), `github.com/google-deepmind/formal-quantum-computation`, `github.com/eigenorbit/eigenkit`, the eigenkit LinkedIn post (transcribed by hand, as the mancilla post was) and Zenodo 19069313 (linked to wang-2026). (3) The 4 identities F170 inferred or matched by title (arXiv 2307.05821, 2407.15539, 2611.23645; Oh and Kais 2211.13267) confirmed against each paper's own journal reference, or reported. (4) F169: a paper with no free copy (most likely Cybenko 1989, Springer, and Chen's 2022 UNSW thesis) goes on the hand-download list with its reason, and D takes the next list paper in its place | 150m (30 intakes at 5m) + 25m (5 sources) + 15m (identities) + 10m (copies) = 200m | 30 arXiv or landing-page fetches, paced; minutes | Claude, top tier |
| D | **F114, 60 papers: the 31 named and 29 from the list.** (1) The 29: list places 5 to 36 on 2026-12-29, less henry-2021 (read, not applied: Sprint 21's skip rule), macaluso-2020 and da-silva-2012 (no local copy); 29 local PDFs, about 780 pages (pdfinfo, 810 for the 30 before henry is taken out). Provisional: B can reorder the list, and the selection is taken after B. Steps 1 and 2 of F114 checked again at selection. The selection saved in `manifests/sprint22_reading_selection.json`. (2) Sprint 21's reader prompt, on the tiers A verifies; up to 5 local readers; each reviewer reads the paper in full; one apply through `sync_decided_assertion`, verified backup first; a second apply writes nothing. (3) F169's Thanasilp check and a note on each of the 7 HIGHs naming the read of its step and what it found. (4) F114's card snapshot | 20m (selection) + 144m (review and sign-off, 60 at 2.4m) + 30m (F169's check and 7 notes) + 15m (snapshot) = 209m | the reads: about 780 pages for the 29, plus the 31 named (not yet fetched; about 700 to 1,000 pages estimated, Chen's thesis the largest unknown), about 1,500 to 1,800 agent minutes in the background at 0.99 per page (no reading budget). Local Claude Code subagents; no API spend | Claude, top tier (sign-off, certainty); subagent readers and reviewers on A's tiers |
| E | **F157, requote batch 3.** About 470 more "held in part" HIGH items, drawn by the requote script with a new seed, batches 1 and 2 left out. Each item read against its paper by subagents in runs of 25 with controls; every proposed quote checked by `require_verbatim` before any write; a value that says more than its paper cut (standing permission, Sprint 21 q4, q5, q7: written as recommended and reported). Verified backup first; the re-check uses F167's part-by-part prompt (`manifests/sprint21_f167/AUDIT_PROMPT.md`). The 2,015 to 3,456 "held" items F167 put in doubt are not drawn: the card's pool is "held in part" | 90m (the card's 45m; Sprints 20 and 21 each needed about 90m with their decisions) | about 19 subagent runs of 25 items, about 190 subagent minutes | Claude, top tier (sign-off); subagents |
| F | **F171, one regrade tool for Manual Validation.** One script reads a small JSON file (record id, certainty, reason, the decision and its date) and writes certainty and its reason only, after a verified backup, with each reason's quotes checked by `require_verbatim`; dry by default, `--apply` to write; a second apply writes nothing. Test: Sprint 21's q9 rows written by it to a copy of the store match what `sprint21_mv_q9_grades.py` wrote; proven red by injection. The three one-off scripts stay as history | 90m [no-history] | a copy of the store, seconds | Claude, top tier |
| G | **F174, one method for questions, Decisions, Improvements and Requests.** From `D:\Data\Temp\Downloads\IMPLEMENT_DECISIONS_AND_IMPROVEMENTS.v2.md`, with the exceptions below. (1) `docs/DECISIONS_AND_IMPROVEMENTS.md`: when to act, ask, request or propose; the Decision, Improvement and Request templates in one field order; local fictional examples; the fixed letters; the value comparison over 20 sprints; the reply forms and the "Read as" echo; the statuses; the resume display. (2) Every entry point points to it: `CLAUDE.md`, `docs/SPRINT_RETROSPECTIVE.md` (its authoritative section becomes a pointer), `docs/SPRINT_EXECUTION_WORKFLOW.md`, `docs/SPRINT_PLANNING.md`, the skill, the memory files on question shape. (3) `scripts/decisions_register.py`: parse a register; index to heading both ways; duplicate keys and missing END markers; status of each key; the reply parser (d1.a, d1 a, 1. a, q1 a, r1 done, one per line, "all as recommended"; a bare number matching two items is refused); the "Read as" line; the resume display ("Blocks now", "Blocks later", each with What waits; nothing shown when nothing is open). (4) The Stop hook reads the new shape (`### S22-d1`, the index, END markers, "I recommend" with "(recommended)") and still reads the Sprint 19 to 21 q entries unchanged. (5) Tests for each case in the file's section 10 list, each new guard proven red by injection; the rendering check in the terminal named as a check for a person | 90m (document and pointers) + 90m (register script and parser) + 120m (hook and its tests) + 60m (section 10 cases and the review cycle) = 360m [no-history] | the gate runs, minutes | Claude, top tier |
| H | **F175, a refinement that shows the whole backlog.** From `D:\Data\Temp\Downloads\IMPLEMENT_BACKLOG_REFINEMENT.v2.md`, with the exceptions below; after G. (1) `docs/BACKLOG_REFINEMENT.md` rewritten: reconciliation first; the display in three parts (Recommendation in numbered execution groups, all backlog items, details with nine fields: Priority, Estimate, Phase, Platform, Issue, Summary, Scope / Acceptance, Depends on, Readiness), HOLD after; placement rules; the always-included class; readiness states; scope replies ("approve 1-4", "all but 3", pasted lines, the "Scope read as" line, a late addition with its delta line); a local worked example; the skill updated. (2) Every open card (14 on 2027-01-01, HOLD included) gains Status (readiness), the estimate's task kind, Last reviewed, Issue and a Summary; `tests/test_backlog_cards.py` requires them. (3) `scripts/refinement_display.py` checks a saved display: IDs from summary to details and back, unique IDs, the nine fields, HOLD membership and heading, prerequisites before dependents, group totals, a moved item names its rule, the always-included group not scored and within its age, a carrier after its card. (4) An estimate log (JSON) seeded from Sprints 19 to 21's Actuals and `scripts/estimate_anchors.py`: per task kind the median of the last five actuals times 0.8 to 1.4, rounded to 5 minutes, moving at most halfway with fewer than three. (5) Tests for the file's "Verify and hand off" list, each proven red by injection; the display run for Sprint 23's refinement is the first real use | 60m (document and skill) + 65m (14 cards at about 5m) + 90m (display check and tests) + 60m (estimate log and anchors) + 25m (review cycle) = 300m [no-history] | the gate runs, minutes | Claude, top tier |

**Sequence**: A first (30m), so the readers run on verified tiers. B
(25m), then C's intake and D's selection, so the 60 readers start and run
in the background, up to 5 at a time. While they read: G, then H (it
uses G's Decisions, Requests and resume display), then F, so all three
are in place for the Manual Validation hand-over and the retrospective.
E beside them, its runs in the background. One apply at a time: E's when
ready, then D's.

**Total**: about 1,304 minutes at the estimates (A 30, B 25, C 200, D
209, E 90, F 90, G 360, H 300), plus about 1,500 to 1,800 agent minutes
of reading and about 190 subagent minutes of requote runs in the
background (a usage-limit pause is waited out, never cut around). Sprint
21 planned 984 minutes and ran from approval to hand-over in about 10.5
hours of wall clock. No findings allowance: verification does not
dominate the scope.

**If a Criterion 3 stop becomes necessary, the cut line is F, then E**:
each moves to the backlog. Deferring approved work is a Class 3 decision
and is never made unilaterally.

**Full suite**: once, before the Manual Validation hand-over (F150).
Every other gate is `.venv/Scripts/python.exe scripts/run_suite.py
--changed`, before every commit, status-only commits included (283db98
had none).

## Exceptions proposed to the team lead's two files

The team lead asked for "minor exceptions you propose for differences in
this repository/solution/application". Each is approved with this plan,
or changed by the team lead's comment. Where a file conflicts with an
older team lead rule, the file wins as the later instruction, and the
rule it replaces is named.

**F174 (Decisions and Improvements)**

- X1. The register stays one file per sprint,
  `docs/sprints/SPRINT_N_DECISIONS.md`. Sprints 19 to 21's files keep
  their shape as history; none is migrated (the file allows this). An
  item shown before G lands uses today's q shape and keeps its key.
- X2. New items take the file's keys, dN, iN and rN, qualified as S22-d1.
  This replaces the 2026-11-07 rule in `CLAUDE.md` ("`q1` for any other
  question or decision"). A reply in the old form ("q1. a") is still
  read, as the file allows.
- X3. The file's fixed option letters replace free a to z, and its
  opening "I recommend x." with "(recommended)" on the option replaces
  "(Recommendation)". An Assumption is answered Y or N, which amends
  `CLAUDE.md`'s "one letter from its options". The hook reads both
  shapes, so Sprints 19 to 21 stay valid.
- X4. Kept as they are: the AskUserQuestion ban and its hook; the Stop
  hook's store-before-show and paste-whole re-ask checks (extended to
  the new shape); Claude never merges; the team lead's standing
  permissions (Sprint 21 q4, q5, q7, q10, q11) and "do as recommended".
- X5. Items are displayed in a fenced `text` block with ASCII hyphens, as
  the file says. Other terminal output keeps bullet lists.
- X6. Every role routes to the team lead, who holds every role
  (`docs/SPRINT_PLANNING.md`, team roles).
- X7. The file's section 9 refinements are recorded in the method
  document as suggestions, not applied.
- X8. The examples are written here, fictional, in this repository's
  terms. The file's historical example and its link to another
  repository are not copied: this repository is public, and
  `tests/test_no_source_repository_process_leakage.py` applies.
- X9. Prepare then ask: the file's default cap of 30 minutes.

**F175 (Backlog Refinement)**

- Y1. The display is saved to `docs/sprints/SPRINT_N_REFINEMENT.md` and
  committed; the status line before it gives the file's full path and
  file URI.
- Y2. The whole backlog replaces the 2026-10-14 rule of at most 20 items
  and an "N more" line.
- Y3. IDs stay F# with no hyphen (F172, not F-172). The Issue field reads
  "None" on a backlog card, since issues here are sprint task cards made
  at approval. The F#-only rule stays for the summary lines.
- Y4. The always-included class: this repository has no dependency bot
  (Dependabot alerts disabled, checked 2027-01-01) and no internal
  registry (PyPI through uv). The class is a security advisory for a
  package in the requirements files, found by the Phase 2.6 scan; its
  age limit is 2 sprints. Nothing is enabled. An outdated package with
  no advisory is not in the class.
- Y5. Every open card is migrated to the new fields (cost in H). A
  card's source stays in its header's "(NEW date, source)" note, where
  the check reads it.
- Y6. Estimate anchors are computed by a script from an estimate log at
  each retrospective, not kept by hand (the "determinate facts are
  computed" rule in `CLAUDE.md`).
- Y7. Placement rules: the file's five defaults, owner the team lead,
  dated 2027-01-01, reviewed at each retrospective.
- Y8. Refinement stays Sprint N's Phase 1 on Sprint N's branch (re-homed
  2026-09-19), which matches the file's "after the preceding sprint
  merged".

## Pre-flights performed at planning (SPRINT_PLANNING.md, capability pre-flight)

- **Phase 2 gates** (2027-01-01): PR #206 merged to develop (eaeab60)
  and PR #213 to main (abff0c2, tagged `sprint-21`); 0 open issues (all
  labels); the working tree clean except `.vscode/` and the telemetry
  files that are never staged. Dependency check: `uv pip list --outdated
  --python .venv/Scripts/python.exe` lists 12 packages behind, among them
  anthropic 2.6.0 (latest 2.25.0), numpy 2.5.5 (2.6.0), pytest 8.4.1
  (9.2.0), pytest-xdist 3.8.0 (3.9.0), python-dotenv 1.1.0 (1.2.5). No
  security advisory is named for any of them here; none is in scope.
  Dependabot alerts are disabled (HTTP 403, 2027-01-01).
- **The reading list** (snapshot as of 2026-12-29): 1,134 papers not
  read in full; Christophe Pere's list still at bc7e127e19; no new PDF in
  `Papers\`. g738 is place 620, so it is not among the 29.
- **The named papers**: none of F172's 3 sources is in the store
  (2027-01-01); F170's 20 new papers and F169's 9 have no local copy
  (their cards, 2026-12-14 and 2026-12-15). Free copies are found at C;
  an arXiv title search at planning returned nothing parseable, so no
  copy is claimed here.
- **F157**: about 3,700 of the 4,672 "held in part" items remain (card,
  2026-12-13).
- **F171**: `scripts/sprint17_q29_q31_grades.py`,
  `scripts/sprint18_q7_grades.py` and `scripts/sprint21_mv_q9_grades.py`
  exist, each with its test.
- **F174**: the Stop hook parses only `## q1.` and `## i1.` headings and
  "(Recommendation)" or "(Recommended)"; `tests/test_question_format.py`
  and `tests/test_block_procedural_question_stop.py` guard the old shape.
- **Plan-to-branch verification** (3.2.2.1): no Task A to H artifact
  exists (no Sprint 22 selection manifest; no `DECISIONS_AND_IMPROVEMENTS.md`,
  `decisions_register.py`, `refinement_display.py` or
  `estimate_anchors.py`; no regrade tool). F114, F157, F160, F169, F170,
  F171, F172, F173, F174 and F175 are open cards.

## Premise falsifier

**The premises**: (a) newer models exist and change a tier (A); (b) the
5 papers can be given a count or a reason (B); (c) the 30 new papers have
free copies (C); (d) 60 papers can be read in full (D); (e) most "held in
part" items need only longer quotes (E); (f) one tool can write every
past regrade (F); (g) the new item shape can be enforced without breaking
the old registers (G); (h) the display can be checked from the saved file
alone (H).

**What would disprove each**: (a) Anthropic's page does not list the
newer models: A records that and changes no tier; (b) no source gives a
count: the reason is recorded; (c) a paper has no free copy: it goes on
the hand-download list and D takes the next list paper; (d) a copy has
no text: D notes it and takes the next; (e) more than 10% of the batch
says more than its paper: E reports the rate and stops before the apply;
(f) Sprint 21's q9 rows written by F differ from the stored ones: F
reports the difference and does not replace the one-off scripts; (g) a
Sprint 19 to 21 register fails the new hook: G stops and fixes the
hook before it ships; (h) a check needs the chat text: H names it as a
check for a person.

**The checks cannot merely confirm**: E's controls carry known answers;
F's test compares with rows written by another script; every new guard in
G and H is proven red by injection.

## Risks

| Risk | Mitigation |
|---|---|
| 60 papers outrun the usage limits | Up to 5 readers; a pause is waited out, never cut around; progress files restart a reader where it stopped |
| A model change in A moves the readers mid-sprint | A runs first, before any reader starts |
| An apply writes an undecided field | `sync_decided_assertion` only; a verified backup first; a second apply writes nothing |
| G's hook change lets a wrongly shaped ask through, or blocks a valid one | The old registers run through the new hook as fixtures; each new rule proven red |
| G and H change how the team lead answers, mid-sprint | Old reply forms stay accepted; the hand-over uses the new shape only after G ships and its tests pass |
| The kit text leaks into the public repository | Examples written here; the no-leakage test; the files read only |
| A requote says more than its paper | `require_verbatim` before any write; each cut reported |
| A write reaches a sibling repository | Sibling repositories read only |
| Session continuity | `sprint_status.json` note at every task start, with the clock time; readers' progress files |

## Definition of Done

- A: each tier verified on Anthropic's pages that day; changes with evidence; the test proven red
- B: 5 papers each with a count or a reason, with source and date; the number left recorded
- C: 30 papers and 5 sources entered, or each paper with no copy on the hand-download list with its reason; the 4 identities confirmed or reported
- D: 60 papers read in full, reviewed and applied once; the selection manifest; F169's check and 7 notes; F114's snapshot; a second apply writes nothing
- E: about 470 items decided and written, backup first; the re-check gives "held" for every requoted item; a second apply writes nothing; the count left recorded
- F: the tool and its test proven red; Sprint 21's q9 rows match
- G: the method document and its pointers; the register script, parser and resume display with tests for each section 10 case; the hook reads both shapes; each new guard proven red
- H: the refinement document, skill and example; every open card migrated; the display check and the estimate anchors with tests, each proven red
- CI green on the sprint PR before Manual Validation

## Out of scope

F166, F161 and F162 (not selected). F138 and F90 (HOLD). Any requote
beyond E's batch, and the "held" items F167 put in doubt. Migrating
Sprints 19 to 21's registers. Enabling Dependabot or any other service.
Copying the team lead's two files into the repository. Any write to
`hsbc-qfraud-phase2`, `hsbc-quantum-fraud-2026` or `spamfilter-multi`.
