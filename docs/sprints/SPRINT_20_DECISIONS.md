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
