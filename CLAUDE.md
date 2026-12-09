# CLAUDE.md

Guidance for Claude Code sessions in this repository. The authoritative process
docs are `docs/SPRINT_EXECUTION_WORKFLOW.md` and the set it names; the
authoritative design is `docs/adr/0004-evidence-based-db.md` and
`docs/adr/0005-reference-library.md`, both ACCEPTED with early-innovation
status.

**This repository is written in US English.** Team lead, 2026-09-17: this was
left ambiguous before (unlike `hsbc-quantum-fraud-2026`, which states it
explicitly, since HSBC is UK-based and the team lead is not). Applies to this
repository's own process and design docs -- ADRs, sprint plans,
`CLAUDE.md`, `docs/*.md` -- not to text quoted or cited verbatim from a paper
or book, which keeps whatever spelling its source used. See F13
(`docs/ALL_SPRINTS_MASTER_PLAN.md`) for the guard that will enforce this.

## What this repository is

The **Evidence Based DB**: a store of assertions, acronyms, technical terms and
papers, each carrying provenance and a derived certainty. Its first consumer was
the HSBC quantum fraud submission
(`github.com/kimmeyh/hsbc-quantum-fraud-2026`, Phase 1, now archived and kept
as history). **Its active consumer is `hsbc-qfraud-phase2`**
(`github.com/kimmeyh/hsbc-qfraud-phase2`, private, at
`D:\Data\Harold\github\hsbc-qfraud-phase2`). The target scope is a domain
knowledge base over quantum machine learning, machine learning, quantum
computing, and the major QC platforms.

**The two repositories consume each other (F79, team lead 2026-10-14):**
"they are both consumers of each other and reads are permitted without
direct prompts from the other - so each could read from each other, but
cannot write to each other".

- **Reads are free, both ways.** A session here reads Phase 2's files
  directly, and a Phase 2 session reads this repository and the store. No
  prompt is needed for a read.
- **Writes never cross.** A change wanted in the other repository goes as a
  prompt the team lead pastes into a session working there.
- **Inbound evidence** (a Phase 2 result entering the store) is read from
  Phase 2's files at a named commit; its provenance names the repository,
  the commit, the file and the run. See `docs/INTAKE_WORKFLOW.md`, "Phase 2
  results".

**It is public** (since 2026-09-15; the documents said private until ADR-0005
A14, 2026-12-08, Sprint 20 q17 = a). The inline-citation rule of ADR-0005
stands: no citation from a consumer repository may depend on this one
resolving. Citations there carry their claim and provenance inline. Records
only, never the PDFs (ADR-0005 section 3), and the store stays outside git.

## What this repository is NOT

Not a paper archive. **ADR-0005 section 3: records, never the PDFs.** Most
published papers are not redistributable and several in the seed set are vendor
or conference material. The `access` field points at a DOI, an arXiv id, or a
local path outside version control.

### The two directories, and which is which

| Path | What it is |
|---|---|
| `D:\Data\Harold\github\EvidenceBasedDB\` | **This repository.** Everything here is version-controlled |
| `D:\Data\Harold\EvidenceBasedDB\` | **Not a repository.** Material connected to the solution that does not belong in git |

The second holds `Papers` (46), `Books` (38), `GitHubRepos` (8) and
`References`. Read from it freely; **never copy its contents into this
repository.** The `access` field on a paper record points there, or at a DOI or
arXiv id.

**The store lives there too, since 2026-10-06** (ADR-0004 A7, Sprint 7 Task
B): `D:\Data\Harold\EvidenceBasedDB\store\evidence.db`, with its verified
backups in `store\backups\`. `store.script_paths` resolves it; the environment
variable `EBDB_STORE_DIR` overrides it. No database and no export is committed:
git holds code and documents only. Tests that check the real data are marked
`live_store` (local only; a missing store fails them; CI deselects them by
their marker, `-m "not live_store"`). A test without the marker finds
pdftotext, this folder and the sibling repositories missing even locally,
as on CI (`tests/conftest.py`, Sprint 9 retrospective I7), so a missing
marker fails at the desk instead of turning CI red.

Every repository on this machine lives under `D:\Data\Harold\github\`. The
first attempt at seeding this one put the git repository inside the non-repo
directory, which conflated the two; corrected 2026-09-14 by cloning to the right
place and removing the misplaced copy.

## Early innovation: expect revision

Both ADRs are Accepted AND early-innovation. That pair is deliberate and the
distinction matters: **Accepted means the decision is made; early-innovation
means it is expected to change.** After roughly 20 papers, review both ADRs
against what actually happened, using the six questions each one carries.

Revisions are recorded as **dated amendments at the bottom of the ADR**, never
as edits in place. A document that silently becomes correct teaches nobody why
it was wrong.

**An amendment that reports counts against the live store states, up front,
that every count is a snapshot as of its own date.** Team lead, 2026-09-18: a
bare number in a document with restrictions on in-place edits reads as a
durable fact unless explicitly scoped to a point in time, and this store's
own content grows continuously (papers and assertions are added over time by
design). Sprint 2's ADR-0004 A4 and ADR-0005 A1 amendments were retrofitted
with this qualifier after the fact; add it from the start on any future
amendment that reports a measurement (a count, a percentage, a distribution)
rather than a qualitative decision.

## Standing rules (see docs/SPRINT_EXECUTION_WORKFLOW.md for the full set)

- All PR merges are the team lead's action, at every level. Claude never merges.
- `--no-verify` is banned.
- Every assertion originates in a source with provenance. **A record that cannot
  say where its value came from is the defect this whole system exists against.**
- **Determinate facts are COMPUTED, never typed by hand; once computed, they
  may be stored.** If a command or an artifact can answer it, a resolver
  computes it. The result may be stored and used without computing it again
  when it carries four things: the resolver, the source it read (a file, a
  query, a URL), the source's state when computed (a SHA-256, a commit or a
  date) and the date computed. It is computed again only on evidence: the
  source's fingerprint changed, a check or a read found a mismatch, or a
  re-check date it carries has passed. A value without those four things is
  a copy, and a copy is the defect. This is the rule the consumer repository
  learned the hard way: one value restated in five documents drifted in three
  of them, and none of the five said where it came from. Team lead,
  2026-12-04: "If this repository 'Determinate facts are COMPUTED' - we
  computed them, then they can be stored and not re-computed every time
  unless we determine it needs to be re-computed based on some evidence."
  Until then the rule read "COMPUTED, never stored ... the database holds a
  resolver, not a copy". ADR-0004 A11 and ADR-0005 A12 record the change.
- **A paper is read in full, with no budget.** Every section, appendix and
  proof; no cap on assertions; each theorem entered with its statement and
  conditions quoted. A plan's estimate is a forecast, never a limit on a
  read, and a usage-limit pause is waited out, not cut around. Team lead,
  2026-10-25: "It is far more important to read them all, get all the
  conclusions, profs, assertions... than some budget ... ensure that all
  future paper reads have no budget." Enforced on reader prompts by
  `tests/test_reader_prompts.py`; F57's card holds the history.
- Reading level escalates ONE grade at a time from 8 toward a PhD ceiling, and
  the level achieved is recorded. Grades 13 to 16 are acceptable; a CLUSTER at
  17 or above is a finding about the source document, not about the glossary.
- **This repository's sessions may READ `spamfilter-multi` and
  `hsbc-quantum-fraud-2026` (their repos and their Claude Code memory
  directories) but must never WRITE to either.** Team lead, 2026-09-15:
  research into those repositories -- porting a convention, checking a
  backlog item, reading a memory file -- is expected and stays fine; writing,
  editing, or running a write-shaped command against either from an
  EvidenceBasedDB session is not, and needs a session already working in
  that repository instead. **`hsbc-qfraud-phase2` is under the same rule**
  (its repository and its Claude Code project directories; F79, team lead
  2026-10-14): read freely, never write; a wanted change goes as a pasted
  prompt. Hook-enforced:
  `.claude/hooks/block_sibling_repo_writes.py`, on both the `Bash|PowerShell`
  and `Write|Edit|NotebookEdit` PreToolUse matchers.

## Things Claude Should NOT Do

Added 2026-09-15. These carry forward preferences Harold has stated
repeatedly in other repositories (spamfilter-multi) that never made it into
hsbc-quantum-fraud-2026's own `CLAUDE.md` and so could not have carried
further into this one at seeding. Also recorded as memory files (see
`feedback_*.md` in this repository's memory index) -- kept in both places
deliberately: `CLAUDE.md` is read in full every session, memory is recalled
selectively, and a rule that lives only in memory has already been missed
once for exactly that reason.

- **Don't present an improvement, question or decision in any shape but
  the one in `docs/SPRINT_RETROSPECTIVE.md`, "Presenting improvements,
  questions and decisions (AUTHORITATIVE)".** Team lead, 2026-11-07: each
  item is numbered (`i1` for a retrospective improvement, `q1` for any other
  question or decision) with a brief title, then What it is, What it
  prevents and/or catches, Prevention or control, Long-term value,
  Evidence, Extends, Effort, and options
  `a.` to `z.` each with its pros and cons, the recommended one marked
  "(Recommendation)". Harold answers "i1. a i2. c q1. b" or "all as
  recommended". The test is mechanical: if Harold cannot answer with an
  item number and a letter, it is formatted wrong. Not the AskUserQuestion
  tool's multiple-choice UI, and not prose. Applies to yes/no ("a. Yes
  b. No"), option comparisons, and path selection, inside or outside any
  auto-advance window -- only the FORMAT is at issue, not whether asking is
  allowed. (Until 2026-11-07 the form was a numbered list answered by a
  digit, with a "Recommend N" line.)
  **Treat AskUserQuestion as a banned tool call in this project, full stop
  -- do not evaluate whether a given question "fits" it.** Violated in this
  repository in Sprint 2 (2026-09-17) immediately after already being
  corrected for the same thing earlier in the SAME session, with this rule
  present the whole time: "This is not how to ask question, please
  research, update as needed to prevent in the future." Checking that the
  rule exists is not the same as stopping to apply it before the tool
  call -- there is no case where the tool call is the right move here.
- **Don't lead a decision option with the mechanism; lead with the
  outcome.** Each option says first what Harold gets: how often, how long,
  what it costs, what is lost. How it works follows, and only where it
  changes the choice. Sprint 7 (2026-10-08) asked Q12 as "site mode against
  API mode"; the team lead answered "I do not understand and need more
  info", and the decision turned out to be how often to re-check at all.
  (Sprint 7 retrospective I3; extends the numbered-question rule above.)
- **Don't drop or change a commitment silently.** When Claude stops doing
  something it told Harold it would do, or does it differently, the NEXT
  message says so and why, and the sprint_status note records it. Sprint 7
  promised at 12:28am to re-probe 107 records, dropped it after measuring a
  1% yield, and disclosed it only at Manual Validation, two days later.
  (Sprint 7 retrospective I4.)
- **Don't phrase a decision question so "yes" could mean two different
  things.** Each question needs one unambiguous answer form: one letter
  from its options. A compound question carrying two decisions ("approve
  the text? And where should it be hosted?") is two items, not
  one. **A question with lettered options is never titled as a yes/no
  question, and every decision marks one option "(Recommendation)".**
  Sprint 8 (2026-10-13): Q5 was titled "Should the 7 past release merges be
  tagged too?" over numbered options, so the answer "yes" had to be
  interpreted; Q7 had no recommendation line, so "as recommended" bound to
  nothing and Q7 was asked again. Before sending, check each question for
  both. (Sprint 8 retrospective I1.)
- **Don't point Harold back to something he would have to scroll for.**
  "The plan from earlier," "as listed above," "per my previous message" all
  point at content that may be many screens back, behind tool output and
  test runs. Re-present the full instructions in every message that asks him
  to act -- validation steps, manual steps, unanswered questions with their
  options intact. This binds hardest at Phase 5.3 Manual Validation, handed
  over once and then followed by hours of review and fixes before he
  actually validates: re-present the full validation plan every time, not a
  reference to it.
  **From Sprint 19 on, every q and i is written in full to
  `docs/sprints/SPRINT_N_DECISIONS.md` BEFORE it is shown, and each re-ask
  pastes every open entry from that file unchanged** (F151, team lead
  2026-11-22). The Stop hook blocks a reply that asks an item not in the
  file, leaves out an open entry, or changes an entry's text.
  **A short reminder is a re-ask too** (F158, team lead 2026-11-29:
  "always re-ask the full questions/decisions/improvements before asking
  for their answers"): any message that asks for an answer pastes every
  open entry whole, even the third time in an hour. Two Sprint 19
  reminders gave q12 as a three-line summary and passed the hook, which
  now blocks that shape too.
- **Don't ask for plan approval without presenting the plan in full.**
  Team lead, 2026-11-29 (F158): "always present the sprint plan for
  approval". The Phase 3.7 request shows every task with its scope and
  estimate, the sequence, the total and the cut line, and every open plan
  question; never "the plan is in SPRINT_N_PLAN.md". Hook-enforced
  (`block_procedural_question_stop.py`).
- **Don't touch more than one file/surface on a request without echoing the
  requirement back first.** One sentence: "I understand you want X to happen
  on Y, with Z behavior. Correct?" Wait for confirmation, then proceed
  without asking again for the same task. Skip this for trivial one-line
  fixes and doc-only edits with no scope ambiguity.
- **Don't use grid/ASCII tables for terminal task summaries or manual
  validation checklists.** Use bullet lists. Markdown tables inside committed
  doc files are fine; this is about terminal output readability only.
- **Don't report a batch of completed tasks mid-sprint as though it were a
  stopping point.** Before ending any turn: is every approved task DONE, or
  does a specifically named `docs/SPRINT_STOPPING_CRITERIA.md` criterion
  apply to EACH remaining one? If no, continue with the next task.
- **Don't invent "context window running low" as a stopping reason.** The
  only valid stopping reasons are the named criteria in
  `docs/SPRINT_STOPPING_CRITERIA.md`. If genuinely uncertain whether an
  upcoming task fits, do the task first; a failure for that reason is itself
  the stopping signal, not a guess made in advance.
- **Don't claim a guard works because the suite is green. Prove it FAILS.** A
  test that cannot fail is worse than no test, because it buys false confidence.
  Break the thing it guards, watch it go red, then restore. This is not
  hypothetical here: `tests/test_guard_discipline.py` shipped INTO this
  repository resolving its path one directory above the repo root, so it
  reported a file that exists as absent and skipped. It was fixed 2026-09-14 by
  removing the skip branch entirely, and verified by hiding the document and
  watching the test go red. The Inherited section below records this class as
  history; this entry is the rule.

- **Don't edit any repository file with `sed -i`, `perl -i` or their kin.
  Use the Edit tool (Write for a new file); read with the Read and Grep
  tools.** The Edit tool takes the text verbatim and works every time;
  shell edits failed on quoting and were blocked often. JSON data may be
  changed by a python heredoc that uses the json module. Team lead,
  2026-10-23 (Sprint 11 retrospective I4): "'sed -i' usage has been
  eliminated as innefective and results in many errors". The same rule
  stands in spamfilter-multi ("`sed` - Use the Edit tool instead") and
  Phase 2 (TROUBLESHOOTING.md, Sprint 24 IMP-4). Hook-enforced:
  `.claude/hooks/block_unraw_escape.py` blocks an in-place edit of any
  repository file, and treats a search pattern that names sed as data.

- **Don't create a second working folder for this repository without
  asking.** All work happens in `D:\Data\Harold\github\EvidenceBasedDB`;
  another branch is a `git checkout` away. Sprint 17 made
  `EvidenceBasedDB-sprint17` with `git worktree add` unasked: the main
  folder could not switch branches, the status footer read the wrong
  folder, and combining them (q24) cost two merges and a second Manual
  Validation hand-over. Team lead, Sprint 17 retrospective i1 = a
  (2026-11-10). Hook-enforced: `.claude/hooks/block_worktree_add.py`
  (a shell `git worktree add` and the EnterWorktree tool).

- **Don't stage a commit without reading what you are staging.** Run
  `git status --short` first and account for every entry. `git add -A` is fine
  once you have. It happened here: a review-findings commit swept in an
  unrelated, uncommitted PowerShell-to-Python hook conversion whose message
  described none of it. The commit was unwound and split.

- **Don't act on a recalled memory without checking it against current repo
  state first.** Compare its date and claims against git log, sprint status,
  and the docs it references before trusting its "next steps" -- a memory
  that was true when written can be stale by the time it is recalled.

## Inherited from the consumer repository, and why

The sprint methodology, the hooks and several tests were copied from
`hsbc-quantum-fraud-2026` at seeding. They are carried because they encode
failures that were paid for once:

- **`test_hook_registration.py`** -- two hooks there were registered with a
  single backslash before `block-`, which JSON parses as U+0008, so they pointed
  at nonexistent files and were skipped SILENTLY for the whole of their life. A
  retrospective recorded one of them as working.
- **`test_guard_discipline.py`** -- a guard named for catching a regression must
  say how it was proven to fail. Three guards there shipped vacuous; two were
  caught by review rather than by the injection their docstrings claimed.
- **`test_no_em_dashes.py`** -- a documented style rule decayed the moment
  attention moved, and a reviewer found fourteen violations.
- **`test_changelog_currency.py`** -- its own threshold was wider than the lapse
  it was written to catch, so it passed on its own defect.
- **`test_sprint_documents.py`** -- the three-doc rule, unenforced for twelve
  sprints.

The pattern across all five: **a rule that lives only in a document decays; a
rule with a failing test does not.** Write the test.
