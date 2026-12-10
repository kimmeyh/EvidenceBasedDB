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
