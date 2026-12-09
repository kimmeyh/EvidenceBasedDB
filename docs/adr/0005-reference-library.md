# ADR-0015: Reference-paper library with retrieval, outside this repository

## Status

**ACCEPTED 2026-09-14** by the team lead.

What acceptance covers, all of it decided in review rather than as first
drafted: **a paper is a source of assertions, not a record in itself**; tiers as
adjudication depth rather than drafting effort; `applicability` pointing at
ADR-0014's contexts instead of its own vocabulary; `certainty` derived
GRADE-style with named reasons rather than a percentage; `supports` and
`contradicts` as relations between assertions; records not PDFs; and full-text
search before embeddings.

What it does NOT cover: **no implementation is authorised by this document.**
F72 was scoped as investigation and design, and building is a separate card.

**Accepted does not mean settled**, exactly as in ADR-0014. See "Maturity"
below: the schema details are expected to move at the 20-paper checkpoint (F75),
and revisions are recorded as dated amendments rather than edits in place.

**Why this was accepted rather than left Proposed**, recorded because the
distinction caused confusion: early-innovation status governs how much a
document may CHANGE; ADR status governs whether a decision has been MADE. They
are independent, and ADR-0014 is both Accepted and early-innovation. Leaving
0015 at Proposed while building against its decisions would have produced the
gap this project keeps finding -- a practice that is settled and a record that
says otherwise.

Depends on **[ADR-0004](0004-evidence-based-db.md)** (Evidence Based Database) for its storage decision. If
0014's storage changes, this ADR changes with it.

### What remains genuinely open

Narrow, and neither blocks anything:

1. **Does the library ship beyond internal use?** Currently internal, like the
   glossary. A Phase 2 appendix is plausible and would raise the review bar.
2. **What the record looks like after 20 papers have tested it.** The checkpoint
   in "Maturity" exists for exactly this, and F75 cards it.

## Date

2026-09-12

## Maturity: EARLY INNOVATION, revision expected

**Team lead, 2026-09-14: these ADRs and the database itself cannot be written in
stone. After importing roughly 20 papers we expect to find that some of this
works, some does not, and some fields need adding. That is expected, not
failure.**

This matters because "Accepted" on an ADR normally signals a settled decision --
the PDF toolchain, the results-store schema, the branch model. Those were
accepted after the practice had been exercised. **This design has not yet met a
single imported paper.** Reading it with the same finality would be a category
error, and would make the first necessary change feel like a defeat.

### The first checkpoint: 20 papers

At approximately 20 imported papers, review both ADRs against what actually
happened and record the answers:

| Question | What a bad answer looks like |
|---|---|
| Which fields were never filled? | A field nobody populated is dead weight; remove it |
| Which fields were filled with the same value every time? | Not carrying information; probably belongs in the context |
| What did we want to record and have nowhere to put? | The additions this checkpoint exists to find |
| How long did team-lead adjudication take per paper? | The number the whole design is constrained by (2c) |
| Did the tiers land where predicted? | If everything is `read`, tiering is theatre |
| Did any `supports` or `contradicts` link get used? | scite's 0.8% says these are rare; zero at 20 papers is uninformative, zero at 200 is a finding |

**Revising after that review is the expected outcome, not an admission.** A
design that survives its first twenty papers unchanged has probably not been
tested against them.

### What revision does NOT mean

Two things stay stable through the early phase, because changing them costs more
than it saves:

1. **Provenance on every record.** The reason this system exists. A field can
   come or go; a record that cannot say where its value came from is the defect
   the whole thing is built against.
2. **Contexts as the partitioning mechanism.** Adding contexts is expected;
   replacing contexts with tags would undo the one structural idea taken from
   forty years of Cyc.

Everything else is provisional until the practice says otherwise.

### How revisions get recorded

Not by editing these ADRs in place. **A dated amendment section at the bottom**,
naming what changed and what observation forced it -- the same discipline the
preregistration uses, and for the same reason: a document that silently becomes
correct teaches nobody why it was wrong.

## Context

### What the team lead asked for

Deep-dive summaries of quantum-machine-learning, quantum-computing and classical
machine-learning papers, analysed for applicability to:

- **Dirac-3** -- the continuous-variable optimizer this project has measured;
- **gate-based work** via Amazon Braket and Classiq, which the proposal commits
  to unconditionally for Phase 2;
- **non-quantum methods** (tensor decompositions and similar) that might carry
  the same structural idea without a device.

Stored **outside** this repository, **referenceable from** it, and searchable in
a RAG-like way for future use.

### Why this is worth building rather than keeping a folder of PDFs

This project has already been damaged twice by reading papers imprecisely, and
both times the error reached a submitted document:

- **F53** found the AutoXGB dataset misattributed -- a benchmark figure quoted
  against the wrong dataset entirely.
- **A28** corrected "we did not find this paper before freezing" about Loke et
  al., which the freeze itself names as H1a with its exact protocol. We had read
  it, and the claim that we had not was false.

A third case ran the other way and is the model to preserve: during Sprint 12 a
review agent **flagged its own reviewer's claim as wrong** about FG22/5 §5.12,
having checked the source text. That is what a reference library should make
routine rather than exceptional.

### The constraint that shapes the design

**A citation from a public evidence repository must resolve for a reader who
does not have the other repository.** This repository is public, judged, and its
Appendix C stakes a reproducibility claim on things resolving. A dangling
cross-repository pointer would be a new instance of the defect class this
project keeps finding.

That gives two honest options, and only two: the library is public as well, or
every citation into it carries enough inline context to stand alone.

## Decision

### 1. Lives in the Evidence Based DB

**Decided 2026-09-13**: the reference library is a record class inside
**`EvidenceBasedDB`** (ADR-0014), which is **private for now**. Papers are a
fourth class beside `assertion`, `acronym` and `term`.

While that repository is private, section 5's inline-citation rule is a hard
constraint rather than a preference: a pointer into a private repository does
not resolve for the public reader this repository has.

F39 and F72 are the same shape: **structured records carrying provenance and
confidence, retrievable, maintained outside prose.** They should share the
storage decision rather than making two.

Concretely: **SQLite store of record plus a committed deterministic export**, as
ADR-0014 specifies. A paper record is a fourth record class alongside
`assertion`, `acronym` and `term`.

That is not a tidiness argument. Two stores mean two schemas, two export
formats, two retrieval paths and two places for a fact about a paper to drift
from a fact about a number -- which is the problem both cards exist to solve.

### 2. What a paper record holds

**Records are TIERED.** At 2,000-plus papers a single record shape is the
design's biggest risk; see section 2c. Fields are marked by the tier that first
requires them.

**The paper record is PROVENANCE plus screening state.** The claims themselves
are assertions (2b2), and they carry their own certainty, links and checks.

| Field | Tier | Meaning |
|---|---|---|
| `id` | seen | Stable, human-readable, e.g. `loke-2026-cvqboost` |
| `tier` | seen | `seen` \| `screened` \| `read` -- how far anyone has gone in mining it (2c) |
| `citation` | seen | Full bibliographic record plus DOI or arXiv id. **Pulled from an API, never hand-typed** |
| `access` | seen | Where the PDF lives. **Never the PDF itself** -- see below |
| `context` | seen | Context(s) from ADR-0014's list: `qml`, `platform:dirac-3`, `method`, ... |
| `disposition` | seen | One line: why it was worth recording, or why it was rejected. **A rejected paper is still a record** |
| `applicability` | screened | **Context ids** it bears on, plus a sentence saying why. Not a separate vocabulary -- see 2d |
| `yields` | screened | **The assertion ids extracted from it.** The field that makes this a source rather than a summary |
| `evidence` | read | What the paper measured, on what data, with what controls. A property of the STUDY, so it stays here |
| `mined_by` | read | Who or what extracted the assertions, and when |
| `checked_against_source` | read | **REQUIRED at this tier.** A date plus who or what checked it, or the literal `never` |

**Everything else moved to the assertion**, which is where ADR-0014 already
defines it: `claim` becomes the assertion's own text; `certainty` and
`certainty_reasons` attach per assertion, so Loke's 0.8108 and Loke's protocol
description are graded separately; `supports` and `contradicts` become relations
BETWEEN assertions with papers as provenance; `citation_context` -- the sentence
making the claim -- belongs to the assertion it supports; and `fidelity` and
`reading_level` are already assertion-level fields in ADR-0014.

There is no `verdict` on a paper any more. **A paper is not true or false; its
assertions are.** F53 is the proof: one extracted claim was misattributed while
the rest of that paper was fine, and a paper-level verdict could not have said
so.

The last field is the one that earns the build, and it is **required with an
explicit `never` rather than left blank** (team lead, 2026-09-12). Blank is
ambiguous: it cannot distinguish *nobody has checked this* from *someone forgot
to fill the field*, and those call for opposite responses. `never` is a
statement a person made; a blank is an absence a reader has to interpret, which
is the same reasoning that makes a skipped test worse than a failing one.

F53 and A28 were both failures of nobody having checked the source recently
enough. A record that says `never` out loud is visible in a way a confident
summary is not.

It also carries `reading_level`, `fidelity` and `prerequisites` from ADR-0014.
A paper summary is subject to the same escalation rule as a glossary term:
start at 8th grade, climb one grade at a time until honest, record where it
landed.

The `contradicts` relation in section 2f is deliberate. A library that can only
record supporting work is a bibliography for a conclusion already reached.

### 2b2. A paper is a SOURCE OF ASSERTIONS, not a record in itself

**Team lead, 2026-09-14: "Just like we used the 5 or so papers in the challenge
submission, we will use each paper judicially to understand what is verifiable
about ML, QML and QC, then apply it to our DB, so each paper results in several
entries that are backed up or refuted or something in between."**

This is the structural correction to this ADR, and the submission already proves
it. I had a paper as one record with a `claim` field. **The submission never
used papers that way.**

Verified against the shipped documents. Four cited papers yielded at least eight
distinct checkable assertions:

| Assertion | From | What it is |
|---|---|---|
| KNN reaches 0.8108 on ULB | Loke et al. | A reproducible target |
| CAD reaches 0.7423 | Loke et al. | A comparator |
| target AUC-PR 0.80 | Loke et al. | The H1a replication bar, IN THE FREEZE |
| 23 of 24 cells favour the quantum arm | Emami et al. | A prior-work result |
| ADASYN 1:1 gives 0.8855 vs 0.8826 | Emami et al. | A specific measured pair |
| device limit 949 variables | QCi guide | **A constraint we designed against** |
| 23 dB dynamic-range limit | Emami et al. | The basis of the A31 resolution finding |
| "hybrid photonic-electronic ... non-convex optimization" | Nguyen et al. | How the vendor characterises the device |

**Each of those is separately checkable, separately citable, and separately
capable of being wrong.** F53 proved the last point: the AutoXGB dataset
misattribution was ONE assertion extracted from one paper being wrong, while
everything else about that paper was fine. A paper-level `verdict` field could
not have expressed that.

And `949` appears NINE TIMES in the preregistration alone, plus the proposal.
That is the duplication problem this whole system exists to solve, and it is
paper-derived.

#### What this changes in the schema

**The assertion is the unit. The paper record becomes provenance for
assertions**, plus the screening state that says whether anyone has mined it
yet.

    paper record          -- bibliographic, access, tier, disposition
      |
      +-- yields --> assertion (context: qc,  "Dirac-3 device limit is 949 variables")
      +-- yields --> assertion (context: qml, "KNN reaches 0.8108 AUPRC on ULB")
      +-- yields --> assertion (context: qc,  "effective analog resolution ~23 dB")

Consequences, each of which simplifies something I had made complicated:

1. **`claim` moves off the paper record.** A paper does not have *a* claim; it
   has several, and they belong in the assertion class ADR-0014 already defines.
2. **`supports` and `contradicts` become relations between ASSERTIONS**, with
   papers as their provenance. That is what "backed up or refuted or something
   in between" means: our assertion that Dirac-3 resolves ~200 levels is
   supported by Emami's 23 dB and by our own A31 measurement, from two
   independent sources.
3. **`certainty` attaches to the assertion, not the paper.** This is strictly
   better: Loke's 0.8108 and Loke's protocol description do not deserve the same
   certainty just because they share a source.
4. **"Something in between" gets a home.** Not every extracted assertion is
   supported or refuted. Most are simply *recorded and unchecked* -- which is
   what `checked_against_source: never` already says, now at the right
   granularity.
5. **The paper `tier` still matters** and means what 2c says: how far anyone has
   gone in mining it. `seen` = we know it exists. `screened` = an agent pulled
   the assertions out. `read` = the team lead adjudicated them.

#### Why this is the right unit, in one line

**We do not cite papers in our documents. We cite claims.** The submission's
appendix does not say "see Loke et al."; it says the H1a replication target is
AUC-PR 0.80 and names where that came from. The database should store what the
documents actually reference.

### 2c. Tiers, because 2,000 papers is a screening problem

**Team lead, 2026-09-14: the library will eventually hold more than 2,000
papers, many of which we will reject but must look at first.**

### The correction that matters: our readers are agents, not people

My first draft of this section applied the prior art uncritically and got the
economics wrong. **Team lead, 2026-09-14: "ours is different. There are not
people looking at each paper, we are a single agent looking at each paper with
many running in parallel and at 1% of the speed or less."**

That is right, and it invalidates the argument I had built. I wrote "at 2,000
papers a ten-minute record is 333 hours" -- a figure that silently assumes a
HUMAN writing each record. The collector's fallacy literature is entirely about
human cognition: "the mistaken belief that having a text at hand increases our
knowledge" is false FOR A PERSON because a person must read it to know it. Its
named failure modes -- processing overhead as "a part-time job",
research-mode-as-procrastination, maintenance burden -- are all costs in human
attention, which is scarce, serial, and resents drudgery.

**An agent reading 2,000 papers has none of those properties.** It is parallel,
it does not procrastinate, and a thorough record costs nothing it minds
spending. So the premise "records are expensive, therefore most papers should
not get one" is mostly WRONG here. **Most papers can get a full record.**

### What still transfers, and it is not nothing

Three things survive the correction, and one gets WORSE at agent speed:

1. **Your review time is still scarce and serial.** An agent can read the paper;
   only the team lead can decide a verdict is trustworthy. That cost does not
   parallelise.
2. **"No purpose, no feedback mechanism, produces nothing"** is agent-
   independent. A library nobody reaches for is useless however cheaply it was
   built -- and it gets there FASTER at agent speed.
3. **Maintenance decay** is agent-independent. `checked_against_source` going
   stale does not care who wrote the record.
4. **Volume without judgement gets worse.** Two thousand confident-sounding
   records nobody adjudicated is a MORE dangerous artifact than fifty
   hand-written ones: it looks authoritative and it scales the error. This
   project has met that failure at small scale already -- three published claims
   that were false and internally consistent.

### Tiers stay, but they mean adjudication depth, not drafting effort

| Tier | What it asserts | Whose cost |
|---|---|---|
| `seen` | An agent recorded it exists and why it was or was not pursued | Agent, negligible |
| `screened` | An agent extracted the claim and proposed a verdict | Agent, negligible |
| `read` | **A source was genuinely opened and the record adjudicated** | Team lead, real |

The tier is now a claim about **how far the record has been verified**, not a
budget. That makes `read` meaningful in a way a drafting-effort tier never was:
it is the tier at which `checked_against_source` must be non-`never`.

**Rejecting a paper still leaves a trace.** Cheap for an agent, and it prevents
re-screening the same paper in six months.

Systematic-review screening remains relevant for ORDERING -- which papers reach
the team lead first -- rather than for reducing how many get records. Their
practice automates exclusion and accepts roughly 5% recall loss [30-70% workload
reduction, and 65-85% with LLM screening, PMC12306261]. We do not need that
trade: exclusion stays adjudicated, because an automated wrong rejection is
invisible and we are not paying by the record.

### 2d. `applicability` points at contexts; it is not its own vocabulary

**Team lead, 2026-09-14: agreed, collapse it.**

The earlier draft gave `applicability` its own four values -- `dirac-3`,
`gate-based`, `classical`, `none` -- written before ADR-0014 established
contexts. Two lists then named the same things in different words, so adding a
platform meant remembering to add it in both places, and missing one would leave
them disagreeing.

That is precisely the defect this project keeps meeting: B1's variable count
read 78 in three documents and 91 in two, because the value was maintained in
five places instead of one.

**`applicability` now holds context ids from ADR-0014's list.** One vocabulary,
so it cannot drift from itself.

### 2e. `certainty` is DERIVED with named reasons, following GRADE

The earlier draft carried a 0.0-99.9% confidence number. **A percentage cannot
be argued with**, which makes it a worse instrument than it looks: `62%` is
unfalsifiable, and this project's whole posture is that claims should be
checkable.

GRADE, the standard clinical medicine uses to grade a body of evidence, is built
the other way round:

- Four levels: **high, moderate, low, very low**.
- **Starting level depends on study type** -- randomised trials start high,
  observational studies start low [Cochrane Handbook ch. 14].
- **Five named downgrade reasons**: risk of bias, inconsistency, indirectness,
  imprecision, publication bias. One level for serious concerns, two for very
  serious.
- **Three named upgrade reasons** for non-randomised work: large effect,
  dose-response, opposing plausible confounding.
- A floor: certainty cannot fall below very low however many reasons apply.

**The reasons are the audit trail, and they are the part worth having.** A
record saying *"started high, measured on hardware; downgraded one level for
imprecision, single seed"* can be checked, disputed and corrected. A record
saying `62%` cannot.

This maps onto machinery this project already has. Evidence tags set the
starting level -- `[HW]` starts higher than `[PROJ]` -- and our existing caveats
are downgrade reasons under other names: the score-degeneracy caveat is
imprecision, the single-seed spot checks are imprecision, the adversarial
control that never converged is risk of bias.

### 2f. `supports` and `contradicts` link to assertion ids

**Team lead, 2026-09-14: add the contradicts field and use it whenever
possible.** Adding a `supports` field alongside it, for a reason from the data.

scite classifies 1.6 billion citing statements as supporting, contrasting or
mentioning. The distribution:

> **92.6% mentioning, 6.5% supporting, 0.8% contrasting** [scite]

**Fewer than one citation in a hundred contests what it cites.** Not because
papers rarely conflict, but because contesting is costly to write and easy to
omit. So an explicit `contradicts` link does work that no citation count does,
and it will be rare and disproportionately valuable.

`supports` earns its place separately: "which papers back this claim" is the
question we will actually ask when writing Phase 2 documents.

Both link to assertion ids in the Evidence Based DB, which is the transitive
query that would fire ADR-0014's **graph-store trigger** -- "what depends on
this assertion if it changes". Noted there, not built here.

### 2b. Contexts, and the first record

**Team lead, 2026-09-13: arXiv:2308.04445 enters the library, and it is NOT
associated with the HSBC challenge.** That is the first record, and it is a
useful test because it is the first one whose context is not `hsbc-2026`.

It also surfaces something the two-context sketch (`hsbc-2026` versus `world`)
did not cover. This paper is neither: it is not evidence for a fraud-detection
claim, and it is not a general world fact. It is **methodology for the library
itself** -- we are building an evidence base partly from what it says about how
Cyc does it.

So the initial contexts are three, not two:

| Context | Holds | Example |
|---|---|---|
| `hsbc-2026` | Assertions specific to this project | amendment count, campaign totals, B2's +0.0256 |
| `world` | Facts true independent of any project | 2+2=4, E=mc^2, standard acronym expansions |
| `method` | How we build and reason, including about the library | arXiv:2308.04445 |

Cyc's lesson applies here directly: contexts factor out shared assumptions
rather than tagging records, so assertions inside one get terser and reasoning
within it gets faster. About 10,000 named contexts exist in Cyc, kept down by
COMPUTING contexts rather than reifying every combination [LM23 p15]. Three is
the right number to start with, and the rule is to add a context only when
assertions genuinely share an assumption that the existing ones do not.

**A paper record is scoped by context, not by project tag.** A future project
reusing the library gets `world` and `method` for free and adds its own context.

#### The first record, as it would be written

THE PAPER RECORD -- provenance and screening state only:

    id:                       lenat-marcus-2023-trustworthy-ai
    tier:                     read
    context:                  method
    citation:                 Lenat, D. and Marcus, G., "Getting from Generative
                              AI to Trustworthy AI: What LLMs might learn from
                              Cyc", arXiv:2308.04445, 31 July 2023
    access:                   arXiv:2308.04445
    disposition:              Methodology for this library. Mined in full for
                              ADR-0014; it corrected two beliefs we had recorded
    applicability:            method
    evidence:                 Position paper. No experiment, no measurement. All
                              claims about Cyc are reported by its creator
    yields:                   cyc-truth-values-four
                              cyc-no-numeric-confidence
                              cyc-general-prover-disabled
                              cyc-hl-module-count
                              cyc-context-count
    mined_by:                 2026-09-13, Claude, pp. 1-16
    checked_against_source:   2026-09-13, Claude, read pp. 1-16 directly

ONE OF THE ASSERTIONS IT YIELDS -- the interesting one:

    id:                       cyc-general-prover-disabled
    class:                    assertion
    context:                  method
    value:                    Cyc's general resolution theorem prover was
                              switched off about a decade before 2023, after
                              timing out on over a million consecutive queries
                              where it was called as a last resort
    provenance:               lenat-marcus-2023-trustworthy-ai, p14 footnote 9
    citation_context:         "we quietly turned the general theorem prover off,
                              so it never gets called on!"
    certainty:                moderate
    certainty_reasons:        Started LOW -- position paper, first-author
                              testimony about the author's own system, no
                              independent verification possible. UPGRADED one
                              level for admission against interest: this concedes
                              that the system's most general component never
                              worked, which is costly to disclose and therefore
                              credible. NOT upgraded further: still unverifiable
    supports:                 heuristics-over-general-reasoning
    contradicts:              (none recorded)
    fidelity:                 exact
    reading_level:            11
    checked_against_source:   2026-09-13, Claude, read p14 directly

A SECOND ASSERTION FROM THE SAME PAPER, graded differently:

    id:                       cyc-hl-module-count
    value:                    Cyc had 20 heuristic-level reasoners in 1989 and
                              over 1,100 by 2023
    provenance:               lenat-marcus-2023-trustworthy-ai, p13
    certainty:                low
    certainty_reasons:        Started LOW -- position paper. NOT upgraded: a
                              round self-reported count with no definition of
                              what counts as a module and no way to check it.
                              Unlike footnote 9 this is favourable to the
                              author, so the admission-against-interest upgrade
                              does not apply

**Two assertions, one paper, different certainty.** That is the whole argument
for making the assertion the unit. A paper-level `certainty` field would have
had to average an admission against interest with a self-flattering statistic,
and the average would have been wrong about both.

**Note what `certainty_reasons` is doing, because it is the whole argument for
the GRADE model.** Neither record asserts a number. Each says where the level
started, what moved it, and what deliberately did not move it further. A reader
can disagree -- is an admission against interest really worth a level? -- and
that disagreement is possible only because the reason is written down.

`confidence: 72%` would have been unarguable and therefore weaker. Same
distinction this project has met repeatedly: a figure with provenance can be
checked; a figure without one can only be believed.

### 3. Copyright: store records, never redistribute papers

The `access` field holds a DOI, an arXiv id, or a local path **outside version
control**. Published papers are under copyright and most are not redistributable;
this repository already declines to redistribute its datasets for the same
reason, and the README says so.

**Summaries and extracted claims are our own writing and are ours to store.**
Verbatim quotation stays short and attributed.

### 4. Retrieval: start with search over the export, not a vector database

**Phase one: full-text search over the committed export.** Inspectable in a way
an embedding-similarity miss is not: a search that returns the wrong paper shows
you why.

**REVISED 2026-09-14.** I wrote "tens-to-low-hundreds of records ... for a long
time" when the scope was one project's references. At 2,000-plus papers that is
wrong, and the embeddings trigger should be expected to fire EARLY rather than
treated as a distant possibility. The trigger itself is unchanged -- a recorded
instance of search failing to surface a paper that was in the library -- but the
expectation is not.

The tiering in 2c helps here too: `seen` records carry a one-line disposition,
so even the rejected majority is searchable for "did we already look at this".

**Phase two, only on evidence it is needed: embeddings.** The trigger is a
recorded instance of search failing to surface a paper that was in the library.
Not before.

This ordering is deliberate. "RAG-like search" names a technology; the
requirement is *finding the right paper again*, and this project has repeatedly
found the simpler instrument sufficient once the problem was measured rather
than assumed.

### 5. How this repository cites into it

Inline, self-contained, with a pointer: the citation carries the claim and its
provenance in the sentence, and the library id is an identifier for the reader
who wants more. **This repository never requires the library to be resolvable.**

Phase 2 documents, written under a different confidentiality posture (T&C §7
binds on receipt of non-public material), may depend on it more directly. That
decision waits for acceptance.

## The falsifier for this whole card

**The honest null hypothesis: a private, hand-curated paper library may not beat
simply searching Semantic Scholar when you need something.** The prior-art
research found no source establishing that it does, and that absence is worth
stating rather than glossing.

This project requires a premise falsifier on any card justified by a measurement
(Sprint 8 improvement 2), and the same discipline applies here.

**Falsifier, to be checked at 100 records and again at 500:** if we are not
REACHING FOR the library when writing -- if the honest answer to "where did you
get that" is still a fresh search -- then it is not working, and it should be
scrapped rather than maintained out of sunk cost.

The measurable version: **count how many library records are cited in the next
document we write.** Zero at 100 records is a strong signal. It would mean the
library is a collection rather than a tool, which is the collector's fallacy
arriving on schedule.

**The second thing to watch is maintenance decay.** The research found no
evidence on how quickly such libraries go stale once the initial burst ends, and
that is the failure I would bet on. `checked_against_source` makes it visible:
if the median age of that field grows monotonically, the library is being
collected and not used.

## Alternatives considered

### A folder of PDFs with a README
- **Description**: what most projects do.
- **Pros**: zero build; zero schema.
- **Cons**: no provenance, no extracted assertions, no record of whether anyone checked the source. It is exactly the state that produced F53 and A28.
- **Why rejected**: the failure mode is already on record, twice.

### A reference manager (Zotero, Mendeley)
- **Description**: adopt an existing tool.
- **Pros**: mature; handles citation formats; already has PDF management.
- **Cons**: its data model is bibliographic, not analytical. There is no natural home for `applicability`, `yields`, or `checked_against_source`, which are the fields that would have prevented our actual defects. Exporting into our own schema means maintaining two systems.
- **Why rejected**: it solves citation formatting, which is not the problem.

### A separate store from the fact database
- **Description**: build F72 independently.
- **Pros**: each can move at its own pace.
- **Cons**: two schemas, two exports, two retrieval paths, and two places for the same fact to drift.
- **Why rejected**: the shapes are identical; the duplication would be the defect.

### Vector database from day one
- **Description**: embed everything, semantic search immediately.
- **Pros**: handles paraphrase; scales.
- **Cons**: opaque failure. A miss returns plausible wrong papers with no signal that it missed, which is the same class as a green suite that asserts nothing.
- **Why rejected**: premature at this scale. Kept as phase two, gated on measured need.

## Consequences

### Positive
- Paper claims become checkable, with a visible record of whether anyone checked.
- The `contradicts` relation gives disconfirming work a place to live.
- Shares one storage decision with F39 instead of inventing a second.
- Phase 2 starts with a searchable body of prior work rather than a folder.

### Negative
- A second cross-repository dependency, and the same provisional-boundary caveat.
- Writing a good paper record is slow; a bad one is worse than none because it
  looks authoritative.
- **A summary can be confidently wrong.** `checked_against_source` and
  `certainty_reasons` are the mitigations, and neither is automatic.

### Neutral
- Adds a fourth record class to a schema designed for extension.

## Preregistration touchpoints

None. This is tooling outside the frozen methodology and requires no amendment.

## Open questions for the team lead

1. ~~Does this share ADR-0014's repository, or sit beside it?~~ **DECIDED
   2026-09-13**: same repository (`EvidenceBasedDB`), separate record class. One
   decision, one export pipeline.
2. ~~Which papers seed it?~~ **DECIDED 2026-09-13**: the submission's own
   reference list seeds it. That is the set most likely to be re-read during
   judging, and the set where a misreading has already cost us twice (F53, A28).
3. ~~Is `checked_against_source` a hard gate for `verdict: use`?~~ **DECIDED
   2026-09-13: YES, adopted provisionally -- try it and watch for trouble.**

   **RE-EXPRESSED 2026-09-14**, because the restructure in section 2b2 deleted
   `verdict` from the paper record: a paper is not true or false, its assertions
   are. The gate is now on **tier**, which section 2c already defines: a paper
   reaches `read` only when `checked_against_source` is not `never`, and an
   assertion may not be cited in one of our documents unless the paper that
   yields it has reached `read`. Same rule, expressed against a field that
   exists.

   Enforceable because `never` is explicit, so the gate is a comparison rather
   than a null check. An unverified paper may be cited as `unverified` but
   cannot support a decision.

   **Adopted with the expectation that it might chafe**, and the failure mode to
   watch for is a specific one: if the gate makes people record a perfunctory
   check just to clear it, it has made things worse rather than better -- a
   date in a field that nobody honoured is weaker evidence than an honest
   `never`. If that starts happening, the right response is to relax the gate,
   not to tighten the wording. Revisit after the seed set is loaded.

## References

- ADR-0014 (Evidence Based Database), F39, F72
- F53 (AutoXGB dataset misattribution), A28 (the Loke et al. prior-work claim)
- Sprint 12: the review agent that correctly rejected its own reviewer's FG22/5 claim
- [`../research/paper-library-prior-art.md`](../research/paper-library-prior-art.md) -- prior-art research, 2026-09-14: the
  collector's fallacy, systematic-review screening tiers, scite's citation-intent
  distribution, and GRADE's derived-certainty model. It is the source for sections
  2c, 2e and 2f, and for the falsifier above
- `docs/references.md`, `docs/research-baselines-best-practices.md`

## Amendments

Recorded rather than edited in place, because this ADR is Accepted. Each entry
names what changed and what observation forced it.

**2026-09-17 (A1): The 20-paper checkpoint (46 papers loaded), walked
against the real store.** Sprint 2 Task E. See ADR-0004's own A4 amendment
for the full evidence walk against all six named questions -- both ADRs
share the same checkpoint and the same six questions, so the answers are
recorded once there rather than duplicated here (the exact drift this
project's own standing rule against restating a value in multiple
documents exists to prevent).

**Every count below is a snapshot as of 2026-09-17, against the store as
it existed that day**, same caveat as ADR-0004's A4: these numbers change
as more papers/assertions are added and should not be read as current at
any later date without re-querying the store.

The section 2 fields this ADR specifically owns: `checked_against_source`
is set (non-`never`) for 1 of 46 papers (the Lenat/Marcus paper, tier
`read`); every other paper is `seen` or `screened` and correctly has no
value yet, since the field is required only at tier `read` (section 2).
`applicability` is populated for 45 of 46 papers (added Sprint 2 Task A;
the one without is the empty seed file, 0 bytes, with no content to
derive anything from). `yields` is populated for exactly 1 paper (Lenat/Marcus,
6 assertions) -- the other 45 papers are at `seen`/`screened` and have not
yet had assertions extracted from them, which is expected at their tier
and not a gap this checkpoint should flag.

**Consequence**: no schema field changes. The `checked_against_source`
gate (section on "Is checked_against_source a hard gate for verdict:
use?") has not yet chafed in practice -- with only one paper at `read`,
there is no evidence yet on whether the gate produces a perfunctory date
just to clear it. Revisit once more papers reach `read` tier.

**2026-09-19 (A2): `screened` defined as practiced; the citation rule
enforced; three field changes.** Sprint 4 Tasks B and C (backlog item F25,
parts D2 and D3), taking decisions Q1 to Q4 approved at Sprint 4 planning.
Forced by the four adversarial reviews of the 18 `screened` records in
Sprint 3 (F7 to F10, record in `docs/sprints/SPRINT_3_F7-F10_REVIEW_RESULTS.md`).

**Every count below is a snapshot as of 2026-09-19, against the store as
it existed after Task C's corrections that day.** The store grows by
design; re-query it rather than reading these numbers as current later.

*What the reviews found that this ADR had allowed.* Section 2 says a
citation is "pulled from an API, never hand-typed"; nothing enforced it,
and every one of the 46 citations had been typed by hand from a PDF. The
primary-source review found a wrong title (`dupont`), a dropped third
author (`kordzanganeh`), a citation with no year whose id carried the
wrong one (`rand`), a duplicate-file claim that hashing disproved
(`mancilla`), and six preprints superseded by published versions the
records never mentioned. Section 2c defines `screened` as "an agent
extracted the claim and proposed a verdict"; all 18 `screened` records
had zero extracted claims, and Amendment A1 had explained that away
rather than reconciled it. And `value`, `provenance` and
`paper_fields.citation` were byte-identical on 45 of 46 papers -- the
one-value-in-three-places drift this project exists against, one layer
below where Sprint 3 had fixed it in the export.

*(a) Section 2c, the `screened` tier (decision Q1, option b).* The tier
table now reads:

| Tier | What it asserts | Whose cost |
|---|---|---|
| `seen` | An agent recorded that the source exists and why it was or was not pursued | Agent, negligible |
| `screened` | An agent recorded a one-line disposition and derived `applicability` from the source itself; **no claims extracted yet** | Agent, small |
| `read` | The source was opened and adjudicated: `checked_against_source` is set (now a schema CHECK), and claims were extracted (`yields`) | Team lead, real |

`yields` is therefore a `read`-tier obligation, not a `screened` one.
The alternative (option a, demote the 18 to `seen`) was rejected because a
real disposition and re-derived applicability are information the 27
`seen` records do not carry. As of this date: 1 `read`, 18 `screened`,
27 `seen`; the 18 have 0 `paper_yields` rows, which the amended
definition now states rather than excuses.

*(b) Section 2, the citation rule, now enforced at the door.* Every
paper declares `citation_origin`: `api` when `access` carries an arXiv id
or a DOI -- the citation and the title are derived by `store/citations.py`
from arXiv, Crossref or DataCite and rendered in one house style;
`hand` only when no resolvable id exists, in which case the citation
ends with a visible "(hand-transcribed from <page>)" marker and `access`
is the real local path outside version control, optionally followed by
" | <url>" for an id-less web page (PMLR, an institutional repository).
A hand-typed citation for an id that would resolve is refused (the F10
defect class); so is a citation carrying audit-trail text, a disposition
that names a tier, and a multi-line disposition. A DOI printed on a paper
but not registered in the DOI system (`udaru`, checked 2026-09-19) is not
an access path; that record is hand-origin with the printed DOI in
`evidence`. `scripts/refresh_citations.py` re-derives every api-origin
citation and reports SAME / DIFFERS / NO-ID; it runs each delivery cycle
(Phase 1.3, design-document currency) so a preprint that gets published
is caught then. Measured this date: 22 api-origin papers, 24 hand-origin.

*(c) Three field changes (decisions Q2 and Q3).* `paper_fields.citation`
is dropped; the citation lives once, in `records.provenance`, and the
export reads it from there. `records.value` is the paper's TITLE (ADR-0004
section 3, "what it is"), no longer a third copy of the citation; 0 of 46
papers now have `value` equal to `provenance`. The read-tier rule
(`checked_against_source` set) is a schema CHECK as well as an
application-layer check, added in the same table rebuild. And every
`paper_applicability` rationale must end with a source anchor by
convention (" -- p.1 keywords", " -- arXiv affiliation block"), regex-
guarded at insert; the convention is applied to the 59 existing
rationales by F25 part D4 (Sprint 4 Task F), which had not run at this
amendment's date. ADR-0004 section 3's reading of `provenance` as "the
artifact that establishes the record" (a local path, an API response and
retrieval date) rather than the citation string is noted as the next
candidate amendment, not taken now.

*(d) Record identifiers (decision Q4).* `rand-2023-...` and its appendix
were renamed `rand-2022-...` after the report's own page ii ("This
research was published in 2022"). A record id that bakes in a fact can
bake in a wrong one; the rename cascaded through 4 child rows while
nothing yet cites the record. Future ids should carry the year only when
it is read from the source, which the door's api path now makes the
default.

*Consequence for section 3 (records, never PDFs).* Unchanged. Hand-origin
records now name the exact local file rather than the words "local file";
the files themselves remain outside version control.

*Revisit when* the first hand-origin record needs a correction the refresh
path cannot make (then the hand path needs its own review cadence), and
when bulk intake (F26, Sprint 4 Task G) first runs at the 1,200-paper
scale under arXiv's 3-second pacing.

**2026-09-19 (A3): three conventions the intake door introduced after A2,
and A2's pending items closed.** Sprint 4 Tasks F, G and H (F25 parts D4 to
D6). **Every count below is a snapshot as of the end of 2026-09-19.**

*(a) Section 3, `access`.* A GitHub repository URL
(`github.com/<owner>/<name>`) is a resolvable identifier beside a DOI and
an arXiv id. Its citation is derived from the GitHub API from identity
fields only (owner/name, description, license, creation date, URL), never
from the moving HEAD, so the periodic refresh stays quiet across ordinary
pushes; the revision a record was read against belongs in
`checked_against_source`. As of this date: 24 api-origin records (17 arXiv,
6 DOI, 1 GitHub) and 24 hand-origin.

*(b) Section 2, non-paper sources.* A book, a reference (article, post,
vendor or training document) or a code repository is recorded in the paper
class, not a new class, with its kind named first in the disposition
(`Book:`, `Reference:`, `Code repository:`) and enforced by
`scripts/intake.py`. This is an interim convention: a `paper_fields.kind`
column is the next candidate amendment, a Class 1 decision recorded in
`docs/INTAKE_WORKFLOW.md` section 10, to be taken before the first bulk
book load. A reference keeps a verbatim local copy under `References/`
because its source may not stay live, and `access` is
`<local copy> | <url>`.

*(c) Section 2, `id`.* For api-origin records the id is derived from the
source of record, `<first author family>-<year>-<five title words>`
(repositories: `<owner>-<name>-github-repo`), and a second load of the same
source is skipped as present. Hand-origin records still receive a
human-chosen id.

*(d) A2's pending items.* The source-anchor convention was applied to every
applicability rationale on this date (87 of 87 rows anchored) against the
context tests recorded in `docs/INTAKE_WORKFLOW.md` section 8 and in
ADR-0004 A5. Five papers reached `read` through the door's own path
(`set_tier` with `checked_against_source` naming the pages read); the first
`contradicts` (3) and `supports` (2) relations of section 2f now exist
between their yielded assertions. Tiers as of this date: 6 `read`, 14
`screened`, 28 `seen`; 13 assertions, 12 `yields` rows.

*(e) Governing design.* `docs/INTAKE_WORKFLOW.md` is the design document
for how a source enters the store; this ADR owns what a record IS, that
document owns how one arrives, and both are amended by dated section.

**2026-10-03 (A4): publication status, ten reference fields, how far a
source was read, and the admission-against-interest rule.** Sprint 6 Task
D (backlog items F34, F36 and F47), taking decisions Q1, Q3, Q6 and Q7
approved at Sprint 6 planning (team lead: "q1. 1 q2. 1 ... q11. 1").
Decided in one amendment with ADR-0004 A6, which owns the assertion
fields; this amendment owns the source fields.

**Every count below is a snapshot as of 2026-10-03, against the store as
it existed before Sprint 6 Task E's migration.** The store grows by
design; re-query it rather than reading these numbers as current later.

*Why.* Three gaps, found three ways. Sprint 5's QMLPapers survey found
six withdrawn arXiv preprints and a retracted journal article, and this
ADR said nothing about a source whose status changed after publication
(F34). Sprint 5 Task D compared every per-entry element of the HSBC Phase
2 bibliography with what a paper record can hold, and found nine elements
with no home, plus a tenth at the retrospective (F36). And section 2's
worked example applies an upgrade for admission against interest to one
assertion and withholds it from another without a sentence stating the
rule (F47).

*(a) Publication status (decision Q1).* A `publication_status` on the
paper record: `published | preprint | withdrawn | retracted`. Exactly
these four; the other kinds the F36 card lists (vendor document, blog,
conference abstract) are already carried by the disposition's kind prefix
(A3 (b)). "Superseded by" is a `superseded-by` source link, field 6
below. Status is a fact about the source, not a context (contexts
partition claims, ADR-0004 section 3b) and not a certainty input alone
(that would hide it from every query). Its effect on certainty is
ADR-0004 A6 (d). The discovery is asymmetric and the design does not
assume an API finds it: arXiv answers a withdrawal (the comment field,
and the PDF returns HTTP 404); Crossref answers a retraction only through
the notice that points at the article (`works?filter=updates:<doi>`), not
through the article's own record.

*(b) The ten fields, stored or computed (decision Q3).* The rule is
CLAUDE.md's: a determinate fact is computed by a resolver, never stored as
a copy.

| # | Field | Kind | Home |
|---|---|---|---|
| 1 | `found_via`: collection and locator ("QMLPapers/2024/manifest.tsv", "HSBC Phase 2 bibliography [DQ-5]") | STORED, a fact about our process | child table, one row per route, so one paper can be found two ways |
| 2 | `read_extent`, per reader and date | STORED, a judgment | child table; vocabulary and gate in (c) |
| 3 | `publication_status` | COMPUTED for api-origin; stored with an anchor for hand-origin | see (a) and the probe rule below |
| 4 | `version_of` (arXiv id to journal DOI) | COMPUTED (DataCite `IsVersionOf`, arXiv `doi`) | probe rule below |
| 5 | `access_status` (open, paywalled, HTTP 403, bot challenge) | COMPUTED by a probe | probe rule below |
| 6 | `source_links`: `code-of`, `dataset-of`, `version-of`, `superseded-by`, `responds-to` | STORED, carrying the evidence sentence | typed relation between SOURCE records; support and contradiction stay between assertions (section 2b2) |
| 7 | affiliations; disclosed conflict of interest (`coi`) | affiliations COMPUTED where the registry carries them; a disclosed `coi` STORED with its anchor (page, section) | `paper_fields` for `coi` |
| 8 | `cited_as`: how a route cited the source | STORED | on the `found_via` row, so comparing it with the registry is a query |
| 9 | reading notes | NOT a field: a note is a claim, and enters as an assertion with provenance | extraction |
| 10 | `metadata_provider`: which registry answered | STORED, set by the door | `paper_fields` |

*The probe rule, for fields 3, 4, 5 and affiliations.* The export must be
deterministic and must build offline, so a resolver cannot be called at
export time. Each computed field is therefore kept as the last result of
its probe, with the probe date and the provider that answered. That row
is a dated measurement, not a copy of the fact: the resolver stays
authoritative, and `scripts/probe_reference_fields.py` re-runs the
probes. A probe that gets no answer (a rate limit, a server error, no
connection) records nothing and keeps the last measurement; a probe never
turns a recorded withdrawal or retraction back into `preprint` or
`published`. Not built as of this date, and put to the team lead at
Sprint 6 Manual Validation: running the probes each delivery cycle
(Phase 1.3), and reporting a probe older than one cycle as stale.

*(c) How far a source was read (field 2; decisions Q3 and Q7).* The
vocabulary is `full | partial: <what> | abstract | html-render | summary
| grep | subagent`. `grep` and `subagent` are added to the F36 card's
list: on 2026-09-28 a research agent grepped Lenat and Marcus 2023 and
reported no source for "reasoners bid on time", which page 14 states.

The `read` tier is now reached only with at least one `read_extent` row of
`full` or `partial` for the reader who sets `checked_against_source`.
`set_tier(..., "read")` therefore refuses `grep`, `subagent` and
`summary` (each with its own test), and by the same rule `abstract` and
`html-render`. A subagent's extraction may still support a `read`
record, as in Sprint 5's pilot, when the lead reader checks the quoted
pages directly and records them as `partial`. The rule binds promotions
from this date; the 12 records already at `read` keep their tier, and
their `read_extent` rows are back-filled from `checked_against_source` by
Sprint 6 Task F.

*(d) Section 2c, `read`'s cost (decision Q7).* A2's tier table puts
`read`'s cost on the team lead. In practice `read` has been reached on
Claude's direct reading, at Sprint 4 Task H and at the Sprint 5 pilot,
and the team lead accepted both. A2 is not edited; its table now reads:

| Tier | What it asserts | Whose cost |
|---|---|---|
| `seen` | An agent recorded that the source exists and why it was or was not pursued | Agent, negligible |
| `screened` | An agent recorded a one-line disposition and derived `applicability` from the source itself; no claims extracted yet | Agent, small |
| `read` | The source was opened and adjudicated: `checked_against_source` is set, `read_extent` is `full` or `partial`, and claims were extracted (`yields`) | The reader who opened it, real (Claude's direct reading qualifies); the team lead adjudicates every learning and any record they choose |

*(e) Admission against interest (decision Q6).* Section 2's worked
example is now a rule. **The upgrade applies only when the claim costs
its author something, and the certainty reason must say what it cost.**
A counterfactual that supports the author's own method does not qualify
(`fourier-wall-incomplete-bar-manufactures-advantage`, entering with
Sprint 6 Task G), and neither does a
count reported favorably (`cyc-hl-module-count`). As of this date the
upgrade is applied twice, and both name the cost:
`cyc-general-prover-disabled` ("costly to disclose") and
`cvqboost-vs-xgboost-auc-under-balancing` ("costly to publish"). Three
other reasons mention the upgrade or the interest without applying it
(`cyc-hl-module-count`, `heuristics-over-general-reasoning`,
`qelm-local-dynamics-match-haar-classically-simulable`). A test checks
every reason that APPLIES the upgrade ("UPGRADED ... for admission
against interest") for a cost phrase ("costly to ..."); a reason that
only mentions it passes. Section 2's open question (is the admission
worth a level?) stays open: the rule says when the upgrade may apply, not
that one level is the right size.

*Consequence for section 3 (records, never PDFs).* Unchanged. The
`access_status` probe records whether a source is reachable; it never
fetches a copy into the repository.

*Revisit when* the first bulk load (Sprint 6 Task J) shows how many
probes go stale per cycle.

**2026-10-06 (A5): search reads the store, not a committed export.** Sprint
7 Task B (F58), with ADR-0004 A7, which retires the committed export.
Section 4's "Phase one: full-text search over the committed export" now
reads: phase one is search over the store itself (`scripts/view.py`, and
SQL over `records`), which sits outside the repository at
`D:\Data\Harold\EvidenceBasedDB\store`. The trigger for embeddings is
unchanged. Section 3 (records, never PDFs) is unchanged: the store holds
records and the files stay where they were; only the store's own location
moved.

**2026-10-08 (A6): the probes are built and capped; a record is re-checked
about every 12 months, not every cycle.** Sprint 7 Tasks C and D (F52,
F53), taking decisions Q5, Q6 and Q7 approved at Sprint 7 planning, and
the team lead's Manual Validation decision of 2026-10-09 (Q12 = 1). A4 (b)
said that running the probes each delivery cycle and reporting a stale
probe were "Not built as of this date"; both are built now, running them
each cycle is not adopted ((c) below), and A4 is not edited.

**Every count below is a snapshot as of 2026-10-08, against the store as
it existed when Task C's bulk run finished.** The store grows by design;
re-query it rather than reading these numbers as current later.

*(a) Source (Q5 = 1).* Each session of `scripts/probe_reference_fields.py`
starts with one arXiv API request. If the API answers, the session uses
the API for status, version and affiliations and parses the abstract page
too, which the access probe fetches anyway (two arXiv requests per
paper). For a paper the API does not answer, the abstract page answers
status, version and access in its place, with the provider "arXiv
abstract page". If the session's first API request gets no answer, the
whole session uses the abstract page alone (one request per paper).
`--site` forces that mode. A withdrawal read from the page wins over an
API comment that does not state it: of the 6 recorded withdrawals, the
page showed 4 that the API comment did not state.

*(b) Pacing and the cap (Q6 = 1, Q7).* Every arXiv request is 18 s after
the previous one (`store.citations.ARXIV_MIN_INTERVAL_S`). A session sends
at most 240 arXiv requests (`ARXIV_SESSION_CAP`), then pauses at least 2
hours. The cap raises before the request over it goes out. A session also
ends after 3 arXiv no-answers in a row, and two such sessions in a row with
nothing answered stop the run. The count, the last request time and the
pause are saved beside the progress file, so a restarted run honors them.
A probe that gets no answer stores nothing, as A4's probe rule says.

*(c) Stale, and why the probes are not re-run each cycle (F53; team lead,
2026-10-09).* Built: `--refresh` re-probes every record measured before
the cycle start, which is computed from the date in the sprint branch's
name, and `--stale` lists those probes and exits 1 when there is one. A
hand-recorded value is a reading with an anchor, not a measurement, so it
is never stale. Not adopted: running `--refresh` at every Phase 1.3. The
team lead, 2026-10-09: most papers do not change after first upload, so a
brief check every 6 to 12 months is enough, and the re-checks must not
land 1,000+ papers in one sprint. Decided (Q12 = 1): a record is
re-checked about 12 months after its last check, with one request per
arXiv paper (the abstract page; site mode in (a)). The schedule that
spreads the re-checks evenly, and the detection of a revised arXiv
version, are Sprint 8 candidate F64 (`docs/ALL_SPRINTS_MASTER_PLAN.md`).
Until F64 is built, Phase 1.3 runs no probe refresh, and `--stale`
against the cycle start is not a Phase 1.3 gate.

*(d) What the bulk run measured.* Task C probed every record that had no
probe: 1,524 records (1,396 arXiv, 100 GitHub, 27 local files with no
public URL, 1 DOI) in 12 sessions, from 2026-10-06 21:36 to 2026-10-08
09:49 (36 hours), with 0 errors and no arXiv refusal. An arXiv record took
36.3 s on average (two requests at 18 s). Results:

- `publication_status`: 1,301 from the API, 107 from the abstract page
  (the API did not answer them, all between about 20:00 on 2026-10-07 and
  00:33 on 2026-10-08), 11 from Crossref.
- `access_status`: 1,519 open, 6 a bot challenge or script shell, 1
  refused (HTTP 403), 1 not found (HTTP 404).
- Affiliations: 13 of the 1,301 API answers carried one (1%), plus 2 from
  Crossref. **Finding:** the arXiv API seldom carries affiliations, so
  field 7's "COMPUTED where the registry carries them" leaves almost every
  arXiv record without one. The 107 records the page answered were not
  re-probed for affiliations: at this rate, 214 requests would add about
  one.

After the run, 611 probes on 321 records, measured on 2026-10-03 and
2026-10-04 by Sprint 6, are stale against this cycle's start (2026-10-06).
Under the 12-month rule in (c) they are current; F64 schedules their
re-check.

*Consequence for Phase 1.3.* The workflow estimated about 20 hours for a
full refresh. Measured, 1,524 records took 36 hours in API mode; a full
refresh of every probed arXiv record (1,551 here) in API mode is about
14 sessions, or about 43 hours, and site mode halves that. Neither runs
each cycle under (c). Spread evenly over a year in 24 parts, about 65
arXiv records come due every two weeks: about 20 minutes in site mode,
well inside one session.

*Revisit when* the first scheduled re-checks show how many measurements
change in 12 months; a field that never changes can be checked less
often.

**2026-10-12 (A7): the staggered 12-month re-check (F64).** Sprint 8 Task
D. The process was proposed at Sprint 7 Manual Validation (2026-10-09) and
approved at Sprint 8 refinement (Q18 = 1); its open points were decided at
plan approval (Q4, Q5 = 1). It replaces A6 (c)'s "until F64 is built".

**Every count below is a snapshot as of 2026-10-12.**

*(a) The schedule, computed and never stored.* Every paper record belongs
to one of 24 half-month sections of the calendar year (1 = January 1 to
15, 2 = January 16 to 31, ... 24 = December 16 to 31): the SHA-256 of its
id, first 8 hex digits read as an integer, mod 24, plus 1. An id never
changes, so its section never does, and a bulk load spreads over all 24.
Its last check is the latest `probed_on` among its probe rows, leaving out
hand-recorded readings (A6 (c): a reading is never refreshed); a record
with none takes its `updated` date (Q4, team lead: "end of the line after
10 months - same algorithm"). Its next re-check is the first start of its
section at least 10 months after the last check. `store/recheck.py`
computes all three; `scripts/view.py paper <id>` shows them. So the first
re-check comes 10 to 22 months after the last check, depending on the
section (the team lead's "first pull about 10 months out, then stagger
1/24th every 2 weeks"); from then on a paper is re-checked every 12 months,
as long as each run is less than two months late. A record with no date to
start from counts as due.

*(b) Who is due, and when it runs.* Phase 1.3 runs
`scripts/probe_reference_fields.py --due --apply --sessions --progress
<file>`: every record whose next re-check is on or before the day it runs.
For the probes measured from 2026-10-03 to 2026-10-08 the first due date is
mid-August 2027; after that about 1/24 of the store comes due every two
weeks. `--stale` stays available but is no longer the Phase 1.3 check.

*(c) Every paper, whatever its kind (Q5 = 1, "but all papers").* arXiv by
its abstract page (one request, inside F52's cap); a DOI by Crossref plus
one request to its landing page; a GitHub repository or any other public
URL by one request to its page; a local path by the file's presence, with
its SHA-256 compared where the record's `evidence` states one (a folder is
present but not hashed; a file that cannot be read is reported). For a
paper whose only access is local, the check is recorded as an
`access_status` probe with provider `local file check`, so its last-check
date moves like any other. For a paper with a local copy and a URL, the URL
answers `access_status` and the file check is a finding only. A missing,
changed or unreadable file is listed.

*(d) The brief check's output: three lists, nothing downloaded.* (1)
Re-pull: an arXiv paper whose abstract page shows a later version than the
first-page stamp ("arXiv:2407.04512v4") of the local copy in
`D:\Data\Harold\EvidenceBasedDB\QMLPapers\`; a paper with no local copy is
not listed. (2) Withdrawn: a status that became `withdrawn` or `retracted`
at this check (a withdrawal already recorded is not listed again). (3)
Newly published: a status that became `published` from `preprint`, or from
no recorded status (marked so), with the version of record's DOI; a
recorded withdrawal or retraction is kept and is not news. A page whose
version cannot be read, or a local copy whose first page has no readable
stamp, is listed as "version unread", never as "no newer version". The
lists are written to `--report` as they grow, and a resumed run adds to
them, so a stopped run loses none.

*(e) Cost.* Per section, about 65 arXiv papers at 18 s (about 20 minutes)
plus about 16 other records (under a minute); a sprint that spans two
sections takes both. Nothing comes due before August 2027, so Sprint 8
measures nothing live; the parser and the schedule are tested on fixtures
and synthetic ids.

*Revisit when* the first year of re-checks shows how often a field
changes, as A6 says.

**2026-10-13 (A8): `--due` lists; `--due --probe` checks.** Sprint 8
retrospective I4, approved by the team lead with I1 to I6 ("apply all 6
now"). It changes A7 (b)'s command. In Sprint 8 a `--due` dry run was
started by mistake and may have sent a few paced arXiv requests, because a
dry run of a probe still probes. Now `--due` alone lists the papers due,
with each one's section, last check and next re-check, computed from
stored dates; it sends no request and writes nothing. The re-check itself
is `scripts/probe_reference_fields.py --due --probe --apply --sessions
--progress <file> --report <file>`. `--due --apply` without `--probe` is
refused. A test proves that `--due` alone makes no request.

**2026-10-15 (A9): a re-check counts only when the paper's own primary
source answered.** Sprint 9 Task C (F74), found by the PR #77 review on
2026-10-13; decided by the team lead at Sprint 9 plan approval, Q4 = 1
("1, but reported at Manual Validation with recommendation to investigate
further or backlog for next sprint"). It changes A7 (a)'s "last check" and
A7 (d)'s lists. Every count below is a snapshot as of 2026-10-15.

*(a) What counts.* The last check is the latest date the paper's own
primary source answered: the arXiv API or the arXiv abstract page for an
arXiv paper; the DOI's registration agency (Crossref or DataCite) for a
DOI; the page itself (the HTTP probe) for a URL or a GitHub repository; and
the file, found present, for a local-only paper. Any other provider's
answer is still recorded, but it no longer moves the clock. Before this, a
DataCite answer for an arXiv paper whose abstract page failed reset the
clock, so the paper left the due list for about 10 months with its version
unread; a local check that found the file missing did the same. A paper
with no primary answer takes its `updated` date, as a never-probed paper
always has, so a failed check leaves it due. `store/recheck.py`
(`PRIMARY_PROVIDERS`, `is_primary_answer`, `last_check`).

*(b) Faults that are not the paper's.* A missing or failing `pdftotext` is
listed as "tool failure", and a probe that raised is listed as "probe
failure". Before this, both read as findings about the paper ("no readable
stamp", "the abstract page showed no version").

*(c) The team lead sees the silent sources.* Each re-check run lists
"primary source did not answer (stays due)", with the providers that did
answer. At Manual Validation each listed paper gets a recommendation:
investigate now, card it for the next sprint, or accept it as due until
the next Phase 1.3.

*(d) Effect on the store.* Of 2,100 papers, 1 (a DOI record) has probes but
no primary answer; no paper comes due before 2027-08-01 under either rule.
The rule therefore does not leave most papers due forever (the plan's
premise (c)).

*Revisit when* a section's re-check finds its primary source silent on
more than 10% of its papers.

**2026-10-15 (A10): `cites`, a computed link between two papers in the
store.** Sprint 9 Task H (F55); decided by the team lead at Sprint 9 plan
approval, Q5 = 1. It adds a sixth type to field 6 (`source_links`).
Every count below is a snapshot as of 2026-10-15.

*(a) What it is.* A `cites` link goes from the citing paper to the cited
one, and both must be in the store. It is computed, never typed: each link
comes from one entry of the citing paper's Crossref reference list
(`works/<doi>`, field `reference`), matched to a store record by DOI, or by
an arXiv id in an unstructured reference. Its evidence names the list, the
date it was fetched and the entry that matched. Records that share the
citing DOI are versions of one paper and never link to each other. It is
not a certainty input; F56's corroboration flag (ADR-0004 A9) reads
`supports`, not `cites`.

*(b) Recorded once, read from both ends.* One row per pair. The incoming
side is a query (`store/links.py` `links_of`, with an index on `to_id`),
never a second row, since a reverse copy would be a stored determinate
fact. The schema change is a table rebuild
(`scripts/migrate_sprint9_cites_link_type.py`, verified backup first, row
count and foreign keys checked before the commit).

*(c) Which papers are asked.* Every DOI the store holds for a paper: from
`access`, and from the `version_of` probe of an arXiv record. arXiv's own
DOIs are DataCite's and carry no reference list, so they are not asked;
they can still be cited. The raw answers are cached outside git
(`<store dir>\crossref_references\`) as the record of what Crossref said on
the fetch date, and a re-run computes the same links from them; a test
recomputes every stored link from the cache. The fetch is serial, 1 s
apart, with the plain User-Agent and no contact address.

*(d) Coverage.* 807 DOIs asked; 792 answered and 15 not found; 750 carried
a reference list (93%, against the plan's 10% falsifier). Of 49,206
references, 38,903 carry a DOI and 5,610 name a store paper. The result is
5,620 links from 674 citing papers to 508 cited ones; 793 of the store's
2,102 papers are at one end or the other. 56 pairs cite each other, which
was checked: published versions citing each other's preprints, not
duplicate records. Papers held only as arXiv records with no journal DOI
are cited but never citing, because arXiv has no reference list to ask.

*(e) What was considered.* A separate table (Q5 option 2) was declined: a
`cites` link is a typed relation between source records, which is what
field 6 is. Matching references by title was declined: it is fuzzy, and a
wrong link would be a fabricated provenance.

*Revisit when* the arXiv-only papers need citing links: their references
would have to come from the PDF text or Semantic Scholar, a different
provider with a different failure mode.

*A10 correction, 2026-10-15 (fresh-eyes review of 4c997a1, the same day).*
A10 (d) says "56 pairs cite each other": it is 28 pairs, 56 links, all
checked as real. "674 citing papers" counts records, so a paper held as
both a preprint and a journal record is counted twice. The review
recomputed every coverage figure from the cache and found them exact, and
found every one of the 5,224 DOI-matched links in the citing paper's list.

**2026-10-23 (A11): a source link may rest on the team lead's recorded
decision.** Sprint 12 Task D (F106); found at Sprint 12 Phase 1.3, added to
the sprint at plan approval, Q3 = 1. Every count below is a snapshot as of
2026-10-23.

*(a) What changed.* Field 6 says a stored `source_links` row carries "the
evidence sentence": a sentence from a source that states the link (a
paper's code-availability line, an arXiv comment), or, for `cites` (A10),
the reference-list entry that matched. One link now rests on something
else. At Sprint 11 Manual Validation (2026-10-22, Q1 = 2) the team lead
chose to link `NVIDIA/auto-ontology-eval` `code-of` the NVIDIA blog record,
although no source names it as the article's code. That link's evidence
is the decision, and says so.

*(b) The rule.* A link may rest on the team lead's decision when no source
sentence states it and the team lead decides it should exist. Its
evidence then names three things: who decided ("team lead"), the date,
and where the decision is recorded (the sprint and question). It also
says plainly that the link rests on that decision. Every other `code-of`
or `dataset-of` link names its source: a URL or identifier the source
prints, or the source's own sentence. A test
(`tests/test_source_link_evidence.py`) checks that every link has
evidence and that a decision-backed one names all three things. It cannot
tell a source's own sentence from other text: 24 links quote a sentence
such as "Code to reproduce our results can be found in Ref. [19]." with
no quote marks or URL. That part is checked at intake, as before.

*(c) Why not a separate link type.* A decision-backed `code-of` is still a
code-of relation; a new type would split one relation in two and make
every reader of field 6 check both. The evidence text already tells the
two apart, and the test keeps a decision-backed link's text whole.

*(d) Scope as of 2026-10-23.* 170 `code-of` links; 1 rests on a decision.
`cites` (5,620) is computed (A10) and never decision-backed.

*Revisit when* decision-backed links pass a handful, or when one is to be
weighed in a certainty: then a stored marker, not a phrase in free text,
should carry the distinction.

**2026-12-04 (A12): a computed field may be stored with how it was
computed (ADR-0004 A11).** Team lead, 2026-12-04, Sprint 20 Phase 3.7:
"If this repository 'Determinate facts are COMPUTED' - we computed them,
then they can be stored and not re-computed every time unless we
determine it needs to be re-computed based on some evidence." This
amendment reports no counts.

*(a) What changed.* A4 (b) opens "a determinate fact is computed by a
resolver, never stored as a copy". From this date a computed field may
also be stored, when it carries its resolver, its source, the source's
state when computed (a SHA-256, a commit or a date) and the date
computed; ADR-0004 A11 states the rule in full. It is computed again on
evidence: a changed fingerprint, a mismatch found by a check or a read,
or a re-check date that has passed.

*(b) What it means for this ADR.* A4's probe rule (the last result kept
with its probe date and provider) was the first case of the rule and
stands unchanged. A7's schedule and A10's `cites` are computed on every
use and stay so. The table in A4 (b) keeps its "COMPUTED" and "STORED"
labels: "COMPUTED" now means "produced by a resolver", whether or not
the result is also kept.

*(c) F159, decided before this amendment (Sprint 20 q1 = a).* A paper's
"Checked against source" line is computed from its newest coordinator
read on each view. The amended rule would also allow storing it on each
apply (q1's option b); q1 = a stands, because computing it costs one
query and cannot go stale.

**2026-12-04 (A13): "Checked against source" is computed from the
reads; the stored field is the first check only.** Sprint 20 Task B
(F159, q1 = a). Every count below is a snapshot as of 2026-12-04.

*(a) What forced it.* Section 2 requires `checked_against_source` on a
"read" paper. It is written once, when the paper first reaches the
"read" tier (at intake, or by `scripts/full_read_apply.py` at a
first-pass read), and no later apply updates it. Sprint 19 Manual
Validation step 3 showed
`qci-applications-portfolio-optimization-on-dirac-3` "Checked against
source: 2026-10-15" while its reads held a coordinator check on
2026-11-29.

*(b) What changed.* The date shown is computed by
`store/source_checks.py` on every view and export: the paper's newest
read whose reader is the coordinator, "Claude". A subagent's read is a
first pass, not a check against the source, and never moves it.
`scripts/view.py` shows it as "Checked against source ... (computed
from the reads)", and the stored field beneath it as "Checked when
first read". The export keeps `checked_against_source` as stored and
adds `last_checked_against_source`, a derived key the rebuild accepts
and never writes back (ADR-0004 A6 (e)). The schema and section 2's
rule are unchanged.

*(c) A label that differs from the plan.* The plan named the stored
field "at intake". 189 of the 1,854 "read" papers reached the tier at
a first-pass read after intake (counted by the applier's wording in
the field), so the view labels it "when first read" instead.

*(d) Measured.* 1,855 papers carry the stored field; 2,575 reads are
the coordinator's. `tests/test_source_checks.py` compares the computed
date with a separate SQL maximum for every paper with a coordinator
read, and was proven red by injection.

**2026-12-08 (A14): the repository is public, and the inline-citation
rule stays.** Team lead, 2026-12-08, Sprint 20 q17 = a.

*(a) What forced it.* Section 1 says this repository is "private for
now", and that while it is private, section 5's inline-citation rule is
a hard constraint. GitHub reports `kimmeyh/EvidenceBasedDB` as public,
and the repository's events show it was made public on 2026-09-15
(read 2026-12-08, while reviewing the team lead's branch ruleset). The
documents said private for almost three months after that.

*(b) What changed.* The repository is recorded as public. Section 5's
inline-citation rule is unchanged: a citation in a consumer repository
still carries its claim and provenance inline. It stands on its own
reasons now, not on privacy: a pointer into this repository can still
move or break, and the store, which holds the assertions, is outside
git and is not published. Section 3 is unchanged and matters more in a
public repository: records only, never the PDFs.

*(c) What is not changed.* Nothing in git changed. No paper or store
file is committed: `.gitignore` excludes `*.pdf` and `*.db`, and `git
ls-files` lists none (checked 2026-12-08). CLAUDE.md's line is
corrected in the same commit.
