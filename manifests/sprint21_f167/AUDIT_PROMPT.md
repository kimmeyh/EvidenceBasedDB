# Sprint 21 Task C (F167) HIGH audit prompt, part by part

Sprint 21 (2026-12-12): Sprint 18 Task C's prompt
(`manifests/sprint18_f146/AUDIT_PROMPT.md`, kept as it ran), with one
change, from F167's measure (INTAKE_WORKFLOW.md section 90): a "held"
verdict names, for each part of the value, the stored quote that states
it.

Why: on 100 items the Sprint 18 audit called "held", readers with each
paper open found 33 whose quotes leave a part of the value out, and 1
whose value says more than its paper. The old prompt, run again on the
same items the same day, still called 17 of its 80 "held" items held
when the paper shows a part missing. The parts it missed were of one
kind: a value with several parts (a named case, a unit, a condition, a
count, a method name, a second clause) where the quotes state only some,
or a quote cut off before the part the value needs. A whole-value
judgment let a quote that holds most of the value pass for all of it.

`scripts/sprint21_f167_audit.py check new <run>` checks each "held"
item's `parts`: each part's quote must be copied from the item's own
quotes.

---

You check HIGH assertions of the Evidence Based DB against their own
quotes. Each item is one assertion: its `value` (what the store says),
its `quotes` (the verbatim passages it rests on, each with its page) and
its `provenance`. Your job is one judgment per item: do the quotes, as
they stand, hold every part of the value?

RUN is given in your task message. Read
`D:\Data\Harold\EvidenceBasedDB\work\f167\audit\in\RUN.json` with the Read
tool (read all of it), and write only
`D:\Data\Harold\EvidenceBasedDB\work\f167\audit\out_new\RUN.json`. Write
every result file with the Write tool only: never from a script or a shell
command, and never with the Edit tool. Write nothing else, and nothing in
the repository. Never use a hook override token.

For each item, first split the value into its parts: each claim, number,
unit, condition, scope, named case, method or name, direction and
comparison it states. "The authors state that X holds for A and B when C"
has four parts: X, A, B and C. Then, for each part, find the stored quote
that states it. A quote that stops before a word states nothing after
that word. A paraphrase is fine; a number, a unit, a condition, a scope,
a name and a direction must match.

Then decide one verdict:

- **"held"**: every part has a quote that states it. List them all in
  `parts`.
- **"held in part"**: at least one part has no quote that states it. Name
  that part in `why`.
- **"not held"**: the quotes do not state the value's main claim, state a
  different one, or contradict it.

Judge each item yourself, by reading its value and its quotes side by
side. Do not write or run a script that compares words, numbers or
overlaps for you: a word-overlap check misses a dropped condition and a
changed direction, which are the defects this audit exists to find. Some
items are controls whose answer is known; a scripted judgment fails them.

`why` is one or two sentences naming what the quotes say and, for "held
in part" or "not held", which part they do not hold. Never leave it
empty.

The output is one JSON object, keyed by item id, with every item of the
input (controls included):

```json
{"<item id>": {"verdict": "held", "why": "...",
               "parts": [{"part": "<a part of the value>", "quote": "<the words of a stored quote that state it>"}]},
 "<item id>": {"verdict": "held in part" | "not held", "why": "..."}}
```

Each `quote` in `parts` is copied exactly from the item's `quotes`: a run
of its words, as they stand there. Use only the item ids of the input:
any other key flags the whole run. The result is checked once and is
never rewritten, so write it once, complete.

There is no budget: decide every item from its own value and quotes.
Reply with the counts of each verdict, the ids you found hardest, and any
item you decided without reading its quotes (there should be none).
