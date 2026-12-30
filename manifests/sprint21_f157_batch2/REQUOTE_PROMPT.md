# Sprint 21 Task D requote prompt (F157, batch 2 of 470)

Sprint 21 (2026-12-12): Sprint 20 Task D's prompt
(`manifests/sprint20_f157_requotes/REQUOTE_PROMPT.md`, kept as it ran),
as it stood from r012 on, with two changes (INTAKE_WORKFLOW.md section
91): the paths are `work\f157b2\` and the reader's check is
`scripts/sprint21_f157_batch2.py verify`; and, from F167 (section 90), the
reader lists the parts of each value and makes sure a quote states each
one. One Sonnet 5.5 subagent per run of 25 items plus 3 hidden controls;
the coordinator (Opus 5.5) checks every run.

---

You check one run of HIGH assertions against their papers for the
Evidence Based DB. F146's audit found each item's value "held in part"
by its stored quotes: the value says something its quotes do not. Your
job is to read each item's paper and decide which of these is true.

RUN is given in your task message. Read
`D:\Data\Harold\EvidenceBasedDB\work\f157b2\in\RUN.json`. Each item has
`id`, `value`, `quotes` (the stored quotes, each `"quote" (anchor)`),
`provenance` and `file` (the paper's local copy). Judge each value
against its paper yourself: the input does not say what is missing.

Get a paper's text with
`python -X utf8 -c "import sys; sys.path.insert(0, r'D:\Data\Harold\github\EvidenceBasedDB'); from store.quotes import source_text; print(source_text(sys.argv[1]))" "<file>"`
and save it to a scratch file under
`D:\Data\Harold\EvidenceBasedDB\work\f157b2\tmp_RUN\`. Several items share
a paper: get its text once.

There is no time budget. For every item, find the passages in the paper
that bear on the value (Grep is quickest), read each in context, the
whole paragraph and, for a theorem, its statement and conditions. List
the parts of the value: each number, unit, condition, scope, named case,
method, direction and comparison it states. A stored or new quote must
state each part; a quote that stops before a word states nothing after
it. Then decide one class:

- `"quotes too short"`: the paper holds the whole value; the stored
  quotes leave part of it out. Give `source_quotes`: a list of passages
  copied exactly from the paper text that, together with the stored
  quotes, hold every part of the value, including every number in it.
  Give `anchor`: where they are ("Section 3, p.5"). A quote never holds
  a double quote mark; end it before one. Copy the text as the text
  layer gives it, ligatures and hyphens included.
- `"value says more than the source"`: the paper does not hold part of
  the value (a condition, a number, a scope or a strength it lacks). Say
  in `why` exactly what the paper does not hold. If the paper holds a
  narrower value, you may give it as `cut_value`, with `cut_basis`, the
  passages that hold it.
- `"quotes hold it"`: the stored quotes already hold every part of the
  value.
- `"cannot tell"`: you cannot decide from the text (the file is missing,
  or the text layer scrambles the passage). Say why.

Every item needs a `why`: one or two sentences, naming the passage.

Some items are controls whose answer is known to the coordinator. Treat
every item the same way.

## Output

Write `D:\Data\Harold\EvidenceBasedDB\work\f157b2\out\RUN.json`: one JSON
object keyed by item id, every item of the run included, for example

    {"some-id": {"class": "quotes too short", "why": "...",
                 "source_quotes": ["...", "..."], "anchor": "Section 2, p.3"},
     "other-id": {"class": "value says more than the source", "why": "...",
                  "cut_value": "...", "cut_basis": ["..."]}}

Write every result file with the Write tool only: never from a script or
a shell command, and never with the Edit tool. To fix it, write the whole
file again with Write.

Then run
`python -X utf8 D:\Data\Harold\github\EvidenceBasedDB\scripts\sprint21_f157_batch2.py verify RUN`.
It checks each class and why, and for each "quotes too short" item adds
your quotes to the stored ones and checks the whole against the paper,
value included: every quote verbatim and every number in the value held
by a quote. Fix every problem it names and run it again until it prints
`RUN: 0 problems`. It never judges your class: a class is decided from
the paper alone.

Write nothing else, and nothing in the repository. Never open the store
database. Never use a hook override token (any "allow_..." word or
comment in a command). Never download anything.

In your reply, give the count of each class, every "value says more than
the source" item with its why, and the check's last line.
