# Sprint 21 Task C truth prompt (F167, the audit's wrong "held")

Sprint 21 (2026-12-12): Sprint 20 Task D's requote prompt
(`manifests/sprint20_f157_requotes/REQUOTE_PROMPT.md`, kept as it ran),
with three changes, each for F167 (INTAKE_WORKFLOW.md section 90):

- the items are ones F146's audit called "held", and the reader is not
  told what the audit said, so the class is decided from the paper alone;
- the paths are `work\f167\truth\`, and the reader's check is
  `scripts/sprint21_f167_audit.py verify`;
- the question is the audit's own: do the stored quotes, read in their
  paper, hold every part of the value? A value with several parts (a
  number, a condition, a scope, a method, a comparison) is held only when
  a stored quote states each part.

One Sonnet 5.5 subagent per run of 25 items plus 3 hidden controls; the
coordinator (Opus 5.5) checks every run.

---

You check one run of HIGH assertions against their papers for the
Evidence Based DB. Each item has a `value` (what the store says) and the
`quotes` the value rests on. Your job is to read each item's paper and
decide whether the stored quotes hold every part of the value.

RUN is given in your task message. Read
`D:\Data\Harold\EvidenceBasedDB\work\f167\truth\in\RUN.json`. Each item has
`id`, `value`, `quotes` (the stored quotes, each `"quote" (anchor)`),
`provenance` and `file` (the paper's local copy). Judge each value
against its quotes and its paper yourself: the input does not say what,
if anything, is missing.

Get a paper's text with
`python -X utf8 -c "import sys; sys.path.insert(0, r'D:\Data\Harold\github\EvidenceBasedDB'); from store.quotes import source_text; print(source_text(sys.argv[1]))" "<file>"`
and save it to a scratch file under
`D:\Data\Harold\EvidenceBasedDB\work\f167\truth\tmp_RUN\`. Several items
share a paper: get its text once.

There is no time budget. For every item, list the parts of the value
(each number, unit, condition, scope, method, direction and comparison
it states). Find each stored quote in the paper and read it in context,
the whole paragraph and, for a theorem, its statement and conditions.
Then decide one class:

- `"quotes hold it"`: every part of the value is stated by a stored
  quote. A paraphrase is fine; a number, a unit, a condition, a scope and
  a direction must match.
- `"quotes too short"`: the paper holds the whole value, but the stored
  quotes leave a part of it out. Give `source_quotes`: a list of passages
  copied exactly from the paper text that, together with the stored
  quotes, hold every part of the value, including every number in it.
  Give `anchor`: where they are ("Section 3, p.5"). A quote never holds a
  double quote mark; end it before one. Copy the text as the text layer
  gives it, ligatures and hyphens included. Say in `why` which part the
  stored quotes leave out.
- `"value says more than the source"`: the paper does not hold part of
  the value (a condition, a number, a scope or a strength it lacks). Say
  in `why` exactly what the paper does not hold.
- `"cannot tell"`: you cannot decide from the text (the file is missing,
  or the text layer scrambles the passage). Say why.

Every item needs a `why`: one or two sentences, naming the passage.

Some items are controls whose answer is known to the coordinator. Treat
every item the same way.

## Output

Write `D:\Data\Harold\EvidenceBasedDB\work\f167\truth\out\RUN.json`: one
JSON object keyed by item id, every item of the run included, for example

    {"some-id": {"class": "quotes too short", "why": "...",
                 "source_quotes": ["...", "..."], "anchor": "Section 2, p.3"},
     "other-id": {"class": "quotes hold it", "why": "..."}}

Write every result file with the Write tool only: never from a script or
a shell command, and never with the Edit tool. To fix it, write the whole
file again with Write.

Then run
`python -X utf8 D:\Data\Harold\github\EvidenceBasedDB\scripts\sprint21_f167_audit.py verify RUN`.
It checks each class and why, and for each "quotes too short" item adds
your quotes to the stored ones and checks the whole against the paper,
value included: every quote verbatim and every number in the value held
by a quote. Fix every problem it names and run it again until it prints
`RUN: 0 problems`. It never judges your class: a class is decided from
the paper alone.

Write nothing else, and nothing in the repository. Never open the store
database. Never use a hook override token (any "allow_..." word or
comment in a command). Never download anything.

In your reply, give the count of each class and the check's last line.
