# All Sprints Master Plan

Created 2026-09-15, structure adapted from hsbc-quantum-fraud-2026's
ALL_SPRINTS_MASTER_PLAN.md (itself adapted from spamfilter-multi). This
document is IN THE REPOSITORY and persists across conversations. Read it
before every sprint (Phase 1/2), update it after every sprint (Phase 7.7/8.2).

**Nothing below is carried from either source repository's history.** This
repository's own sprint count starts at 1. F77 is the one item that crosses
the boundary: it is the consumer repository's own backlog number for "build
the Evidence Based DB," recorded there and tracked here as the reason this
repository exists. No other F# from either source repository applies here.

## Maintenance Guide

- **At each sprint's Phase 7.7, then in Sprint N+1's Phase 1.2 sweep**
  (re-homed 2026-09-19 from "Phase 8.2"): update "Last Completed Sprint";
  add the sprint's row to "Past Sprint Summary" once its SUMMARY doc
  exists; prune shipped items from "Next Sprint Candidates"; add retro
  Category-14 items with new F#s.
- **`docs/sprints/SPRINT_N_SUMMARY.md`** is created at Sprint N's Phase 7 or
  at the latest in Sprint N+1's Phase 1.2, and linked here.
- **IDs**: F# for all features/process/tech-debt items native to this
  repository, starting at F1; next available number; never reuse. A number
  quoted from the consumer repository (F77 and any future cross-reference)
  keeps that repository's number and is never renumbered into this
  repository's sequence.
- **Estimates**: minutes/hours from recorded actuals; `[no-history]` where
  uncalibrated. This repository has no recorded actuals yet; every Sprint 1
  estimate is `[no-history]` by construction.
- `CHECKLIST-Phase2-pre.md` was the live deliverable ledger through Sprint
  18 and is now FROZEN as history (team lead, Sprint 18 retrospective q19 =
  a, 2026-11-24: "we can remove this from being updated in future sprints as
  in the future hsbc phase 2 will read from here"). Each sprint's
  deliverables are recorded in its SUMMARY doc and in this file.

## Past Sprint Summary

| Sprint | Summary doc | Status | Duration |
|---|---|---|---|
| 1 | docs/sprints/SPRINT_1_SUMMARY.md | [OK] Complete | 2026-09-15 to 2026-09-17 |
| 2 | docs/sprints/SPRINT_2_SUMMARY.md | [OK] Complete | 2026-09-17 to 2026-09-18 |
| 3 | docs/sprints/SPRINT_3_SUMMARY.md | [OK] Complete | 2026-09-18 to 2026-09-19 |
| 4 | docs/sprints/SPRINT_4_SUMMARY.md | [OK] Complete | 2026-09-19 to 2026-09-23 |
| 5 | docs/sprints/SPRINT_5_SUMMARY.md | [OK] Complete | 2026-09-23 to 2026-09-25 |
| 6 | docs/sprints/SPRINT_6_SUMMARY.md | [OK] Complete | 2026-09-27 to 2026-10-05 |
| 7 | docs/sprints/SPRINT_7_SUMMARY.md | [OK] Complete | 2026-10-06 to 2026-10-10 |
| 8 | docs/sprints/SPRINT_8_SUMMARY.md | [OK] Complete | 2026-10-10 to 2026-10-14 |
| 9 | docs/sprints/SPRINT_9_SUMMARY.md | [OK] Complete | 2026-10-14 to 2026-10-18 |
| 10 | docs/sprints/SPRINT_10_SUMMARY.md | [OK] Complete | 2026-10-18 to 2026-10-21 |
| 11 | docs/sprints/SPRINT_11_SUMMARY.md | [OK] Complete | 2026-10-21 to 2026-10-23 |
| 12 | docs/sprints/SPRINT_12_SUMMARY.md | [OK] Complete | 2026-10-23 to 2026-10-24 |
| 13 | docs/sprints/SPRINT_13_SUMMARY.md | [OK] Complete | 2026-10-24 to 2026-10-28 |
| 14 | docs/sprints/SPRINT_14_SUMMARY.md | [OK] Complete | 2026-10-29 to 2026-10-31 |
| 15 | docs/sprints/SPRINT_15_SUMMARY.md | [OK] Complete | 2026-11-01 to 2026-11-05 |
| 16 | docs/sprints/SPRINT_16_SUMMARY.md | [OK] Complete | 2026-11-05 to 2026-11-07 |
| 17 | docs/sprints/SPRINT_17_SUMMARY.md | [OK] Complete | 2026-11-07 to 2026-11-10 |
| 18 | docs/sprints/SPRINT_18_SUMMARY.md | [OK] Complete | 2026-11-13 to 2026-11-23 |
| 19 | docs/sprints/SPRINT_19_SUMMARY.md | [OK] Complete | 2026-11-24 to 2026-11-30 |
| 20 | docs/sprints/SPRINT_20_SUMMARY.md | [OK] Complete | 2026-12-01 to 2026-12-08 |
| 21 | docs/sprints/SPRINT_21_SUMMARY.md | [OK] Complete | 2026-12-09 to 2026-12-26 |

## Last Completed Sprint

Sprint 21 is below; Sprint 20 follows it for continuity.

### Sprint 21: 60 Papers, Citation Counts, a Fixed Quote Audit, a Second Requote Batch, a Reranked Pair Screen, and Python 3.14 (2026-12-09 to 2026-12-26, PR #206, merged to develop and to main via PR #213 on 2026-12-29; tagged sprint-21)

Six tasks, six issues (#207-#212). **Reading**: 60 papers read in full
and applied (F114; 4,122 new assertions); 6 citation counts (F160).
**Audit**: F146's wrong "held" measured and a part-by-part prompt cut it
from 34 of 99 to 4 of 59 (F167); requote batch 2, 394 of 462 held (F157).
**Screen**: the rerank measured; it does not lift the known relations
(F165). **Python**: 3.14 in uv-made venvs; hooks fall back to the global
python only when the venv is missing (F164). Store (snapshot 2026-12-26):
47,440 -> 51,562 assertions (14,365 -> 15,754 HIGH); 2,379 papers.
Manual Validation: q4 to q14 (q9 = c, q11 = b; five standing
permissions); F169 and F170 carded. Retrospective: team lead all "Very
Good"; i2 (the validation runner refuses spot-checks), F171 carded (i3);
i1 (the CHANGELOG guard at the desk) skipped and tracked. Full
detail: `docs/sprints/SPRINT_21_SUMMARY.md`.

### Sprint 20: 60 Papers, Two Resolvers, a Current Check Date, Requotes, and a Meaning-Based Pair Screen (2026-12-01 to 2026-12-08, PR #199, merged to develop and to main via PR #205 on 2026-12-09; tagged sprint-20)

Five tasks, five issues (#200-#204). **Reading**: 61 papers read in full
and applied (F114 with F163; the QCi pages with their images); 13 groups
graded by the team lead (q10 to q13). **Computed**: the check date from
the reads (F159, ADR-0005 A13); two Cyc resolvers stored with how they
were computed (F156; ADR-0004 A11, ADR-0005 A12). **Audit**: one F157
batch, 459 requoted plus 33 decided rows (q7, q8, q14). **Screen**: F154
measured and closed; F165 and F166 carded. Store (snapshot 2026-12-08):
43,404 -> 47,440 assertions (13,412 -> 14,365 HIGH); 2,375 papers.
Manual Validation complete; four ADR amendments approved (A11 to A14).
Retrospective: team lead all "Very Good"; i1 (a test for modules CI does
not install), i2 (the SUITE line names the last CI result), i3 (facts in
a question checked first). Full detail:
`docs/sprints/SPRINT_20_SUMMARY.md`.

### Sprint 19: Questions Kept in Full, Free Ids, One Full Suite, and 60 Papers from One List (2026-11-24 to 2026-11-30, PR #191, merged to develop and to main via PR #198 on 2026-11-30; tagged sprint-19)

Six tasks, six issues (#192-#197). **Process**: every q and i stored in
full in `SPRINT_N_DECISIONS.md` before it is shown, hook-enforced (F151);
the plan shown in full for approval and every open item re-asked in full
(F158); the full suite once per sprint (F150). **Ids**: a new assertion
id is free by construction (F155). **Reading**: 456 papers joined the
ledger; one ranked list; 60 papers read, reviewed and applied once (3,292
assertions; F114 with F57). **Audit**: 18 of the 20 "not held" HIGH items
requoted and held (F152); 100 "held in part" triaged, 95 short quotes
(F153). Store (snapshot 2026-11-30): 40,112 -> 43,404 assertions (12,528
-> 13,412 HIGH); 2,374 papers. Manual Validation: q12 lowered 39 stored
grades by the team lead's decision; q14 fixed 41 grade reasons; q15 lists
every read of a paper. Retrospective: team lead all "Very Good"; i1
(every validation step run before the hand-over), i2 (prose questions
blocked), F159 carded (i4). Full detail:
`docs/sprints/SPRINT_19_SUMMARY.md`.

### Sprint 18: The Agreement Map and the HIGH Audit, 30 Papers, and Safer Applies (2026-11-13 to 2026-11-23, PR #183, merged to develop and to main via PR #190 on 2026-11-24; tagged sprint-18)

Six tasks, six issues (#184-#189). **Apply**: one apply function that
writes only the fields a review decided (F147); the ledger names a new
group from the highest number (F149). **Audit and map** on Claude Code
subagents, no API spend (F146): every HIGH assertion with quotes checked
(12,524: 7,834 held, 4,672 held in part, 20 not held), and 490 pairs
screened (54 independent supports, 4 contradicts); nothing written to the
store. **Reading**: F114's 30 papers read in full and applied (2,688
assertions entered); qubit-lab.ch's Evidence page entered (F145); the
documents' counts printed from the store (F148). Store (snapshot
2026-11-22): 37,408 -> 40,112 assertions (11,754 -> 12,528 HIGH); 2,373
papers. Manual Validation: g361's two temperatures LOW (q7); q12's
upgrade rule applied with no qualifying pair; F150 to F154 carded; the
do-as-recommended rule. Retrospective: team lead all "Very Good"; i1
(agents write results with the Write tool only), i2 (the inventory keeps
its timings), F155 carded (i3). Full detail:
`docs/sprints/SPRINT_18_SUMMARY.md`.

### Sprint 17: Test Faster, Then Read on the API Credit (2026-11-07 to 2026-11-10, PR #174, merged to develop and to main via PR #182 on 2026-11-13; tagged sprint-17)

Six tasks, six issues (#175-#180). **Tooling**: the full suite from about
69 minutes to 7 to 11, with a test inventory and last failures first
(F140); reader telemetry out of the gate's tree id and the sign-off fixes
(F142); `view.py paper <id> --full` (F141). **Batch API**: the reader on
the Anthropic credit, dry run by default, the $95 cap and the 2026-11-18
stop (F144, PR #181); 13 papers for $3.00 (2026-11-07), nothing written
to the store. **Reading**: F114's 10 papers read in full and applied
(1,201 assertions entered or changed); the cost per page explained
(F143). Store (snapshot 2026-11-10): 36,209 -> 37,408 assertions (11,491
-> 11,754 HIGH); 2,369 papers. Manual Validation: one working folder
(q24), 8 assertions corrected (q23), 161 papers split into one-paper
groups (q20), the quotes-first reader rule (q28), the Albash and Pere
grades (q29, q31); F146 to F148 carded. Retrospective: team lead all
"Very Good"; the worktree hook (i1), two workflow lines (i2, i4); F149
carded. Full detail: `docs/sprints/SPRINT_17_SUMMARY.md`.

### Sprint 16: Read Once, Check Once, Write Once, Then Test It on 20 Papers (2026-11-05 to 2026-11-07, PR #164, merged to develop and to main via PR #173 on 2026-11-07; tagged sprint-16)

Eight tasks, eight issues (#165-#172). **Tooling**: each PDF's text
extracted once and each quote checked once (F136); each read measured,
with a telemetry file per group, and each "once" put in place (F139);
number-only table cells kept and a stated limit's type named (F134,
F135). **Store**: the two Dunjko records held as one (F137); the
CVQBoost findings record and its seven assertions (F51). **Reading**:
F114's 20 papers read in full (531 pages), including the 6 new papers
on Christophe Pere's list and F57's two named papers. Store (snapshot
2026-11-07): 34,897 -> 36,209 assertions (11,071 -> 11,491 HIGH); papers
at `read` 1,805 -> 1,813. Finding: the scripts' repeated work is gone,
but the agents' cost per page rose (F143). Manual Validation: the
`he-simulation-scope` split, the seventh CVQBoost assertion, F140 and
F141 carded. Retrospective: team lead all "Very Good"; F142 and F143
carded. Full detail: `docs/sprints/SPRINT_16_SUMMARY.md`.

### Sprint 15: Read Every Page, Figures and Images Included, Then Read 100 More Papers (2026-11-01 to 2026-11-05, PR #149, merged to develop and to main via PR #163 on 2026-11-05; tagged sprint-15)

Thirteen tasks, thirteen issues (#150-#162). **Tooling**: re-entry groups
for records left unread (F125); page anchors and latent defects (F126,
F127). **Reading**: OCR of image-only pages by RapidOCR (F115); figures
and embedded images read (F116); F114's 100 papers and the F57 release's
100 records read in full (F114, F133); F128's gaps read or put on the
hand-download list. **Corrections**: Phase 2's F151, F153, F154 re-read
(F124); 10 textbook LOW grades set HIGH by the team lead (F129).
**Inbound**: Phase 2's Sprint 30 results at 43bc362 (F130). The F95 and
F98 releases found nothing new (F131, F132). Store 2,345 -> 2,358 papers
(1,789 -> 1,805 `read`), 23,653 -> 34,891 assertions (8,167 -> 11,071
HIGH); suite 1,485 -> 1,543 tests. Manual Validation: 36 certainty
changes and Q2 to Q9 decided; a team-lead decision is now kept against a
later review or an older script's rerun. Retrospective: team lead all
"Very Good". Full detail: `docs/sprints/SPRINT_15_SUMMARY.md`.

### Sprint 14: Read PHI-OMEGA, Review the 302 Cloud Reads, Then Learn What the Store Says (2026-10-29 to 2026-10-31, PR #140, merged to develop and to main via PR #148 on 2026-10-31; tagged sprint-14)

Seven tasks, seven issues (#141-#147). **Papers**: Brighindi's PHI-OMEGA
paper, posts and code (F119); the F95 and F98 releases (F122, F123).
**Inbound**: Phase 2's Sprint 29 results (F120). **Full reads**: the 302
cloud results rebuilt and reviewed (F117) and F114's local reads, applied
as F114's first release (66 groups; 28 certainty settlements by the team
lead; 18 papers kept out). **Spike**: what the store says, for the fraud
challenge (F118, `docs/spikes/F118_WHAT_THE_STORE_SAYS.md`). Store 2,335
-> 2,345 papers (1,653 -> 1,789 `read`), 10,735 -> 23,653 assertions;
suite 1,424 -> 1,485 tests. Retrospective: team lead all "Very Good"; all
nine improvements option 1: Q1 to Q7 done in the sprint (among them the
applier renamed `scripts/full_read_apply.py` and 900 doubled periods
fixed), Q8 carded as F130, Q9 added to F128. Full detail:
`docs/sprints/SPRINT_14_SUMMARY.md`.

### Sprint 13: Fix Sprint 12's Two Defects, Check the Models, Then Read 800 Records (2026-10-24 to 2026-10-28, PR #131, merged to develop and to main via PR #139 on 2026-10-29; tagged sprint-13)

Seven tasks, seven issues (#132-#138). **Corrections**: the ".;" joins and
the LOW theoretical results' reasons (F107); Phase 2's F162 and three
F102 values (F108). **Process**: the F39 release (F111); every LOW names
its reason; the write-path rule reads parsed code; no reading budget.
**Papers**: Papers and Roadmap checked (F109, F110); all 806 readable
`qml` records, 795 read (F112); the full re-read (F113), 210 records
applied, 302 cloud results waiting for F117. Store 2,334 -> 2,335 papers
(869 -> 1,653 `read`), 2,970 -> 10,735 assertions; suite 1,253 -> 1,424.
Retrospective: team lead all "Very Good"; I1, I2 and I4 applied (a
read-row rewrite stops the apply; read-row updates name their detail;
every commit has its CHANGELOG entry), I3 skipped. Full detail:
`docs/sprints/SPRINT_13_SUMMARY.md`.

### Sprint 12: Fix the Entities, Speed the Suite, Then Read 400 Records (2026-10-23 to 2026-10-24, PR #122, merged to develop and to main via PR #130 on 2026-10-24; tagged sprint-12)

Seven tasks, seven issues (#123-#129). **Corrections**: every stored
"&amp;" and the Cyc quote (F101). **Process**: the full suite in 199 s warm
from 781 s, and the targeted runner mode (F100); ADR-0005 A11, a source
link resting on a recorded team-lead decision (F106). **Inbound**: Phase
2's Sprint 28 results at 10086da (F102). **Papers**: the Classiq challenge
pages and the named repository (F103); Roadmap-to-QML's first release, 21
entered and 20 read (F104); the F57 release of 400 records by up to 5
readers, HIGH only with a named basis (F105). Store 2,302 -> 2,334 papers
(455 -> 869 `read`), 1,595 -> 2,970 assertions; suite 1,175 -> 1,256.
Retrospective: team lead all "Very Good"; I1 (the runner sees store
writes) and I3 (no id starting with "-") applied, I2 carded on F57. Full
detail: `docs/sprints/SPRINT_12_SUMMARY.md`.

### Sprint 11: Enter QCi's Answers, Then Read 200 Records and Every New Paper (2026-10-21 to 2026-10-23, PR #113, merged to develop and to main via PR #121 on 2026-10-23; tagged sprint-11)

Seven tasks, seven issues (#114-#120). **Inbound**: QCi's three emails
(F92, 18 assertions) and Phase 2's F108 ceiling result (F93). **Papers**:
magic state cultivation (F91); 38 new files and the team lead's list
entered and read (F97); the 200-record F57 release read by up to 5 agents
from one ledger (F96, 649 assertions). **Process**: backlog cards adopt
spamfilter-multi's practices (F94); the F39 release (F99). Manual
Validation: a decision-backed `code-of` link, and a computed hand-download
list with a skill. Store 2,284 -> 2,302 papers (224 -> 455 `read`), 793 ->
1,595 assertions; suite 1,084 -> 1,175. Retrospective: team lead all "Very
Good"; I1a, I1b, I2 and I4 applied (quote-mark and figure checks in the
write path; the backup gate; the verdict runner; the Edit tool for every
in-place edit), I3 carded on F57, I5 skipped. Full detail:
`docs/sprints/SPRINT_11_SUMMARY.md`.

### Sprint 10: Fix the Hooks and the Dirac Records, Then Read the Next 74 (2026-10-18 to 2026-10-21, PR #101, merged to develop and to main via PR #112 on 2026-10-21; tagged sprint-10)

Ten tasks, ten issues (#102-#111), all closed. **Hooks**: the code-edit hook stops
blocking read-only commands (F81); the never-write hook covers abbreviated
and program-running git options (F82). **Dirac records**:
`platform:dirac-1` (F84, ADR-0004 A10, approved); Phase 2's Dirac-3S
verification entered (F85). **Sources**: per-instance optimization bounds
(F83); Cyc's stored counts (F50); the DOI probe asks DataCite (F86).
**Reading**: the 74-record F57 release, 64 read with 216 assertions (F89);
the 8 papers with no free copy carded as F90. **Discovery**: off-topic
kinds dropped before ranking (F87); a live re-run entered 91 candidates at
`seen`. Store 2,190 -> 2,284 papers, 557 -> 793 assertions; suite 950 ->
1,084. Retrospective: team lead all "Very Good"; I1 and I2 applied (the
quote check in the write path; the coordinator's edits name their
passages), I3 skipped. Full detail: `docs/sprints/SPRINT_10_SUMMARY.md`.

### Sprint 9: Read the Ceiling Papers, Then Open the Phase 2 Exchange (2026-10-14 to 2026-10-18, PR #88, merged to develop and to main via PR #100 on 2026-10-18; tagged sprint-9)

Eleven tasks, eleven issues (#89-#99), all closed. **Ceilings**: the
ceiling-estimation group read and entered with an answer document (F78);
the 20 remaining handoff facts dispositioned (F46). **The Phase 2
exchange**: free reads both ways, no writes, hook-enforced, with the first
inbound record (F79). **Reading at scale**: the first 76-record F57 slice,
65 read (F80); discovery ranked and triaged, 87 candidates at `seen`
(F62). **Store**: `cites` links (F55, ADR-0005 A10), a computed
corroborated flag (F56, ADR-0004 A9), primary-source re-checks (F74,
ADR-0005 A9), local-file hashes (F48), two identifier forms at the door
(F68, F69). F51 stays HOLD. Store 2,093 -> 2,190 papers, 105 -> 557
assertions; suite 759 -> 950. CI was red unnoticed from 2026-10-15 to
2026-10-18 (three tests lacked `live_store`); fixed, and retrospective I7
now prevents it. Retrospective: team lead all "Very Good"; I1, I3 to I5
and I7 applied, I2 and I6 skipped. Full detail:
`docs/sprints/SPRINT_9_SUMMARY.md`.

### Sprint 8: Read QCi's Newest Guide, Then Build the Yearly Re-check (2026-10-10 to 2026-10-14, PR #77 and PR #84, merged to develop and to main via PR #86 and PR #87 on 2026-10-14; tagged sprint-8)

Seven tasks, seven issues (#78-#83, #85; Task G added at Phase 7). **QCi's
newest material**: the Dirac-3S guide under its own context (ADR-0004 A8,
F65 with F63), and F65's recovered item list as F71: the release, QCi's
benchmarking review (its all-optimal headline contradicted by its own
Table 6) and the site diff since 2026-09-24. **The yearly re-check**: 24
computed sections, `--due` (ADR-0005 A7, A8). Also: develop as the default
branch with `sprint-N` release tags (F66, ADR-0001 A2), Haiku 5.5 (F67),
the QMLPapers manifest check (F60) and the Massoli list (F61). Store 1,947
-> 2,093 papers, 76 -> 105 assertions; suite 617 -> 745. Retrospective:
team lead all "Very Good"; six improvements applied. Full detail:
`docs/sprints/SPRINT_8_SUMMARY.md`.

### Sprint 7: Move the Data Out, Then Measure arXiv Safely (2026-10-06 to 2026-10-10, PR #68, merged to develop and to main via PR #76 on 2026-10-10)

Seven tasks, seven issues (#69-#75), all closed. **Data out**: the store
and backups moved to `D:\Data\Harold\EvidenceBasedDB\store`, the committed
export retired (ADR-0004 A7, ADR-0003 A2, ADR-0005 A5). **arXiv measured
safely**: 18 s spacing, a 240-request session cap, the abstract page as
fallback; 1,524 records probed in 36 hours with 0 errors (ADR-0005 A6). At
Manual Validation the per-cycle refresh became a staggered 12-month
re-check (F64). Content: eight Cycorp papers (F44) and the Dirac-3 reading
pass (F45, 14 assertions). Store 1,875 -> 1,947 papers, 60 -> 76
assertions; suite 572 -> 610. Retrospective: team lead all "Very Good";
seven improvements approved. Full detail: `docs/sprints/SPRINT_7_SUMMARY.md`.


### Sprint 6: Decide the Fields Once, Then Load at Scale (2026-09-27 to 2026-10-05, PR #54, merged to develop and to main via PR #67 on 2026-10-06)

Twelve tasks, twelve issues (#55-#66), all closed. **Fields decided once**:
ADR-0004 A6 (`derivation`, `claim_type`, two computed certainty caps) and
ADR-0005 A4 (publication status, ten reference fields under the probe rule,
the `read` gate, the admission-against-interest rule), both accepted at
Manual Validation, then migrated with a byte-identical round trip.
**Loaded at scale**: 1,402 QMLPapers papers (F32), the Cyc package without
the CVQBoost findings (F41; F51 holds the rest), six withdrawn and one
retracted source (F33), 105 repository links (F35). Store 361 -> 1,875
papers, 23 -> 60 assertions; suite 506 -> 572. Found mid-sprint: intake had
never paced arXiv between entries (since Sprint 4); fixed, then prevented at
the source. Retrospective: team lead all "Very Good"; six improvements
applied now. Full detail: `docs/sprints/SPRINT_6_SUMMARY.md`.

### Sprint 5: Make the Store Durable, Then Fill It (2026-09-23 to 2026-09-25, PR #43, merged to develop and to main via PR #53 on 2026-09-27)

Nine tasks, nine issues (#44-#52), all closed. **Durable first** (F30): the
store rebuilds byte-identically from the committed export, takes a verified
SQLite-API backup before every write, and restores by script. **Then
filled**: the HSBC Phase 2 bibliography (F31, 121 records, 0 refused, F36
carded), QCi's authors, site and package (F5: 108 co-authorship papers, 52
site references, 18 topic-screened papers), and the first computed
synthesis (F28: three learnings over existing primitives, F37 carded). Store
48 -> 347 papers; suite 458 -> 505; zero metered spend. F19 and F29 closed
without implementation. Retrospective: team lead all "Very Good"; eight
improvements applied now, each extending an existing control. Full detail:
`docs/sprints/SPRINT_5_SUMMARY.md`, `docs/sprints/SPRINT_5_RETROSPECTIVE.md`.

**The lesson worth carrying**: the author's own injection-proven tests did
not find the four defects a fresh-eyes reviewer found in the same code; a
review launched at the task's commit is now the rule.

**Sprint 5 scope and decisions, kept here from its "Current sprint" section
(moved 2026-09-27 at Sprint 6 Phase 1.2):**

- **Scope selected 2026-09-23 (team lead, DEFINED)**: F31 (new: download
  and process the HSBC Phase 2 bibliography, then propose the fields it
  shows the store is missing), F30 (store durability), F28 (learn from the
  papers), F5 (QCi deep-dive, with every find added to the store through
  the existing intake path).
- **Closed 2026-09-23 without implementation (team lead):** F19
  (SPRINT_RESUME_GUIDE.md and a startup-check skill): "This is not
  necessary if the sprint execution docs are kept up-to-date. In other
  repositories using the same Sprint framework Coding Agents pick up where
  everything is left off very quickly by looking at github and reading a
  couple of documents. This can be closed." F29 (cold-mode adjudication
  timing): "This is not needed and can be closed." F11's confirm-mode
  number (1.08 team-lead minutes per record) stands as the store's only
  adjudication measurement; the cold-mode number stays unmeasured by
  decision, not by omission.
- **Manual Validation decisions, 2026-09-25** (team lead: "1. 2 2.1 3 1 4. 1
  5. 2 6. add the row it rests on 7 2"): Q1 = 2, then REVISED the same
  morning ("can you pull any of the papers from the authors IF they are
  related to QML, ML or the Zeno effect (can you screen the abstracts to
  determine)"): 21 of 392 unresolved hits entered, marked "authorship not
  confirmed"; Q8 = 2 then removed the three weakest, 18 remain. Q2 = 1:
  retention rule 3's "superseded" clause accepted. Q3 = 1: the six pilot
  `read` promotions accepted; the three learnings stay "awaiting team-lead
  adjudication". Q4 = 1: F37 carded. Q5 = 2: the papers `[IN-2]` and
  `[CL-21]` meant are not added. Q6: the Table 3 rows added under
  `cvqboost-vs-xgboost-auc-under-balancing`, the vendor sentence kept.
  Q7 = 2: `set_tier()` removes "; not yet screened" at every promotion.
  Q9 = 1: Manual Validation complete.


### Sprint 4: Fix the Path, Fix the Records, Measure the Cost (2026-09-19 to 2026-09-23, PR #30, merged to main via PR #42)

Eleven tasks, eleven issues, all closed, run across a local session and a
managed remote session on one branch. **The path**: an ingestion door
(`store/citations.py`, `validate_paper`'s rules) that derives citations from
arXiv, Crossref, DataCite and GitHub and refuses a hand-typed one for a
resolvable id; one intake for papers, repositories, references and books
(`docs/INTAKE_WORKFLOW.md`, `scripts/intake.py`) with `--verify` as a
mechanized F10 protocol; `paper_fields.citation` dropped and a read-tier
CHECK added in one migration. **The records**: every F10 citation and access
defect corrected by re-derivation rather than retyping, 48 papers re-filed
against context tests written down FIRST, five papers promoted to `read`
with GRADE-style assertions and the store's first `contradicts` relation.
**The cost**: F11 measured at last -- 1.08 team-lead minutes per corrected
record, 18/18 accept, recorded with the caveat that it measures confirm-mode
review, not the cold adjudication F10's 599 s compares against (F29 cards
that).

Two ADR amendments (ADR-0005 A2 and A3) plus ADR-0004 A5, all dated, none an
edit in place. Eight retrospective improvements applied the day they were
approved.

**What the reviews found, which is the honest part.** Round 1 (Copilot plus
three Claude reviewers) found five defects including one merge-blocking and
already shipped: an inverted ternary had destroyed `updated_reason` on 44 of
48 paper records, 43 losing the Sprint 1 seed-load note, while the script's
own dry-run gate reported zero refusals. Round 2, run against round 1's own
fixes, found that three of those fixes' guards did not guard -- the
append-only test scanned source text rather than executing the code, so
three rewrites destroyed history with the full suite green; the new citation
marker was a string a caller could type; and the new commit hook drifted its
offsets, blocking at 19 preceding lines and allowing at 20. All fixed
structurally. Copilot separately caught GitHub records routed to `fetch_doi`,
CI red on every fresh checkout, and a hook registered without a timeout.

Suite 255 -> 458 tests. Full detail: `docs/sprints/SPRINT_4_SUMMARY.md`;
retrospective: `docs/sprints/SPRINT_4_RETROSPECTIVE.md` (16 categories x 4
roles; team lead all "Very Good", Development Team nine "Very Good" and four
"Good", each tied to a named lapse). Zero metered spend.

**The lesson worth carrying**: a guard that pins a PHRASING pins nothing.
Two vacuous guards were found in the CHANGELOG checks, and a third was
written during the sprint's own review round. The standard that holds is the
one this repository already had: a test must EXECUTE the thing it guards.

### Sprint 3: Correct the Foundations, Then Measure Adjudication** (PR #20
merged to develop, then develop merged to main via PR #29, both
2026-09-19). Delivered Tasks A-H per
`docs/sprints/SPRINT_3_PLAN.md`: the spamfilter-multi survey with six new
process cards F15-F20 (Task A, F2 Phase 1); five PR #1 code-review
findings fixed at the store/export layer with `validate_paper()`,
per-entry savepoints and shared helpers (Task B, F6); the US English
guard over living process docs, with frozen ADRs and sprint docs excluded
(Task C, F13); `apply_paper_applicability.py` hardened against silent
partial failure (Task D, F14); and four INDEPENDENT model-tier
adjudication reviews of the same 18 screened papers with zero
cross-visibility (Tasks E-H, F7-F10), whose findings -- 4 real citation
defects, 7 cross-record inconsistencies, an unearned `screened` tier and
the value/provenance/citation triplication at the store-write layer --
were consolidated with F12 into F25 at the team lead's direction during
Manual Validation. Four retrospective improvements applied as commits:
dry-run-by-default for write-shaped scripts, an `## Actuals` section in
every sprint summary, delegated-report verification against repo state,
and review-protocol depth recorded as a first-class input to F11/F18. PR
#20 review (Copilot 5, Claude code-reviewer 4, silent-failure-hunter 11)
found two real bugs in the sprint's own work -- the Task B savepoints
committed per entry under Python's legacy sqlite3 mode, and the Task D
script wrote before deciding -- both fixed as all-or-nothing, with
"decide, then write" added to QUALITY_STANDARDS.md, `set_tier()` closing
the validator bypass, and the US English test importing the script's own
exclusion lists. Full detail: `docs/sprints/SPRINT_3_SUMMARY.md`; results:
`docs/sprints/SPRINT_3_F7-F10_REVIEW_RESULTS.md`; retrospective:
`docs/sprints/SPRINT_3_RETROSPECTIVE.md` (16 categories x 4 roles; team
lead all "Very Good", Development Team five "Good"). Zero metered spend.

**The measurement Sprint 3 did NOT produce**: team-lead adjudication
minutes per record (F11), by design -- this sprint produced the four
independent reviews F11 compares against. F11 is now sequenced after
F25 D1-D3 so it measures adjudication of corrected records.

## Current sprint

**Sprint 22** (branch `feature/20261229_Sprint_22`, cut 2026-12-29 at the
Sprint 21 carry-forward, after PR #206 merged to develop and PR #213 merged
develop to main).

- **Scope** (DEFINED, team lead, 2027-01-01, Phase 1.4): "Sprint 22
  Scope should include the below items": F174 (Decisions and
  Improvements) and F175 (Backlog Refinement), both carded from the team
  lead's two files "with minor exceptions you propose"; F173 (the F39
  release); F172, F170, F169; F114 (60 papers, the 31 named counted
  inside); F160 (share 2); F157 (batch 3); F171. The two process items
  were introduced as "Minor function updates that need to be added to
  the backlog and target for next sprint"; read as Sprint 22 scope,
  because the message's first line says "Sprint 22 Scope should include
  the below items". Not selected: F166, F161, F162; F138 and F90 stay on
  HOLD.

## Next Sprint Candidates

Refined 2026-12-29 after Sprint 21 (Sprint 22 Phase 1.2); Sprint 21's
shipped cards F164, F165 and F167 pruned BY HAND (Edit tool, card by
card). F114, F157 and F160 stay: each runs a share every sprint. F169,
F170 and F171 were carded during Sprint 21. Refined 2026-12-09 after
Sprint 20 (Sprint 21 Phase 1.2); Sprint 20's
shipped cards F154 (closed as measured, q6 = b), F156 and F159 pruned BY
HAND (Edit tool, card by card). F163 was cut to its one open step, the
UnderwriteBench leaderboard (q1); its read shipped in Sprint 20. q1 = a
(2026-12-10) closed it, and its card was removed by hand. F114 and
F157 stay: each runs a share every sprint. Refined 2026-11-30 after
Sprint 19 (Sprint 20 Phase 1.2); Sprint 19's
shipped cards F150, F151, F152, F153, F155 and F158 pruned BY HAND (Edit
tool, card by card). F57 is removed too: Sprint 19 folded it into F114
(q7 = a, team lead 2026-11-25), its ranking became F114's order, and its
card history is in git. Sprint 19 Task D step 5 was to make that card
change and was not done in Sprint 19; it was done 2026-12-01. Two
parts of F57's card that were still open became F160 (q5 = b: papers
with no citation count) and F161 (Sprints 9 to 11's theoretical results
stored LOW). F114 stays: Sprint 19 read 60 of its papers. F156 and F157
(Sprint 19 q8 and q9) and F159 (retrospective i4) were carded during
Sprint 19. Refined 2026-11-24 after Sprint 18: F144 to
F149 pruned, and Sprint 18's retrospective i3 became F155.
Shipped and pruned per convention: F1 (Sprint 1); F3, F4, F75, F76 (Sprint
2); F2 Phase 1, F6, F7-F10, F13, F14 (Sprint 3); F11, F15-F18, F20, F25,
F26, F27 (Sprint 4); F5, F28, F30, F31 (Sprint 5); F32-F38, F40-F43, F47
(Sprint 6; F35's 30 unlinked notes continued as F54, F41's CVQBoost part as
F51); F44, F45, F52, F53, F54, F58, F59 (Sprint 7; F53's per-cycle refresh
replaced by F64's 12-month re-check; F54's 10 "unsure" and 140 third-party
repository candidates stay held back in `sprint7_f35_screen.json` and
`QMLPapers\Repos\REVIEW.md`); F60, F61, F63, F64, F65, F66, F67, F71
(Sprint 8); F46, F48, F55, F56, F62, F68, F69, F74, F78, F79, F80
(Sprint 9; F62's open precision note carried as F87); F50, F81-F87 and
the released copies F88 and F89 (Sprint 10; F89's 8 papers with no free
copy carried as F90); F91-F94 and the released copies F96, F97 and F99
(Sprint 11); F100, F101, F102, F106 and the released copies F103, F104
and F105 (Sprint 12); F107, F108, F113 and the released copies F109 to
F112 (Sprint 13; F113's unread groups carried as F114); F117, F118, F119,
F120 and the released copies F122 and F123 (Sprint 14; F114's first
release shipped there, and the card stays for the rest); F115, F116,
F124 to F130 and the released copies F131 to F133 (Sprint 15); F51,
F134 to F137 and F139 (Sprint 16); F140 to F143 (Sprint 17); F144 to F149
(Sprint 18); F150 to F153, F155 and F158 (Sprint 19); F154, F156 and
F159 (Sprint 20); F164, F165 and F167 (Sprint 21); F57, folded into
F114 (Sprint 19 q7 = a). F121 (a spike
carded 2026-10-30) merged into F118 the same day, team lead: "Update
card F118 and sit this in sprint 14 after F117 completes". F39 is
permanent and stays; F57 was permanent until 2026-11-25, when the team
lead folded it into F114; F95 and F98 were permanent until 2026-11-05,
when the team lead folded both into F114. Closed without
implementation: F19, F29 (Sprint 5 scope selection, reasons under Sprint 5
in "Last Completed Sprint"); F49 (Sprint 8 scope selection, Q3 = 1: moot
under ADR-0004 A7, since no committed export exists to drop a context, and
`test_the_live_store_round_trips_through_a_dump` already proves the
on-demand dump's round trip byte for byte). Priorities renumbered at Sprint
8 scope selection (Q2 = 1) in steps of 10, with steps of 2 for items that
sprint together. The superseded stubs F12 and F21-F24 were
removed after F25 shipped; their history lives in the Sprint 3 and 4 docs
and in git. Remaining items below.

### Permanent items

**F39. Evaluate the available models and update the model-assignment heuristics -- PERMANENT (~30m per release) Priority 70** (NEW 2026-09-29; effort re-derived from Sprint 10's release at Sprint 11 Task B, F94)
- Phase: Process (recurring)
- Value: this prevents agent work being assigned to a retired model or a
  tier whose measured outcomes no longer support it.
- Platform: `.claude/model_assignment_heuristics.json`,
  `docs/SPRINT_PLANNING.md` (team roles table),
  `tests/test_model_assignment_heuristics.py`; Anthropic's model
  documentation as the primary source
- Team lead, 2026-09-29: "add to backlog as permenant item and release a
  copy for this sprint: evaluate the models available and update the
  hueristics for how models are assigned to agents."
- **How a permanent item works (first of its kind here)**: F39 is never
  pruned. A sprint that selects it gets a released COPY with the next free
  F# ("F39 release for Sprint N"); the copy ships and is pruned like any
  card, and F39 stays.
- **Each release**: (1) list the models available to this environment
  with id, version and release date, verified against Anthropic's current
  documentation that day, never from memory; (2) record what changed since
  the last release (new models, retirements, price or context changes);
  (3) re-read the heuristics' `learning_log` outcomes since the last
  release; (4) update tiers, task patterns and escalation triggers, and
  the SPRINT_PLANNING.md role table, with each change naming its evidence;
  (5) a failing test guards whatever the release adds.
- Acceptance per release: every tier's facts verified on Anthropic's
  pages that day; the outcomes since the last release logged; each rule
  change names its evidence; its test proven to fail by injection.
- Depends on: nothing

### HOLD Items (waiting on an external event)

**F138. Read in full the books in the store and in the Books folder, with no reading budget (no estimate: as long as the reads take) Priority HOLD** (NEW 2026-11-05, team lead at Sprint 16 scope selection: "split out the reading of any books into a similar backlog items to F114 but for books and put it on HOLD")
- Phase: Sourcing / extraction (books)
- Value: this enables a book's claims to enter the store under a process
  sized for a book, without slowing F114's paper reads.
- Platform: the store; `D:\Data\Harold\EvidenceBasedDB\Books\` (44 PDFs
  on 2026-11-05, none named by a record's `access`); F114's reader
  prompt, review and applier.
- A book is a whole book or monograph (an ISBN, a whole-book DOI with no
  chapter suffix, or a monograph series such as Foundations and Trends) or
  a textbook. A thesis, a review article and a chapter in conference
  proceedings are papers and stay in F114 or F57.
- Candidates found on 2026-11-05 (snapshot as of that date):
  - From F114's ledger, not yet read in full (moved here by the team
    lead's Sprint 16 Q7 = 1, 2026-11-06: monographs are books):
    simeone-2022-introduction-quantum-machine-learning-engineers (229
    pages, read in part) and
    cichocki-2016-tensor-networks-dimensionality-reduction-large (176
    pages, no read row).
  - In F57 (no read row): freericks-2026-quantum-mechanics-done-right-book
    (Springer, its copy in `Books\`) and
    schuld-2018-supervised-learning-quantum-computers (Springer, no copy;
    also on F90).
  - Books already read in full: boyd-2004-convex-optimization and
    dawid-2025-modern-applications-machine-learning-quantum.
  - The `Books\` folder: 44 PDFs, most of them programming books outside
    the store's contexts; each is entered only if it bears on a context.
- On HOLD until the team lead releases it.
- Acceptance per release: each book read in full (every chapter and
  appendix) and applied, or given its reason; the counts before and after.
- Depends on: the team lead's release from HOLD

### Carded at Sprint 10 Manual Validation (2026-10-19)

**F90. Read the eight F89 papers with no free copy, once the team lead has downloaded them (~30m) Priority HOLD** (NEW 2026-10-19, Sprint 10 Manual Validation step 5; HOLD from 2026-10-25)
- Phase: Reading
- **On HOLD** (team lead, 2026-10-25, Sprint 13 scope selection: "Can
  put this one on HOLD for now"). Was Priority 60. All 8 still at `seen`
  with no copy on that date.
- Value: this enables the eight most-cited unread papers (F89's top of
  the ranking) to be read once a copy exists.
- Platform: `D:\Data\Harold\EvidenceBasedDB\Papers\`, a Sprint 11 reading script
- Team lead, 2026-10-19: "can you push the download list of #5 to the
  next sprint." Sprint 10 Task I (F89) selected 74 records; 9 had no free
  copy. Valdez 2023 is retracted and stays out. The other 8 stay `seen`
  with that reason (snapshot as of 2026-10-19):
  - Schuld 2018, Supervised Learning with Quantum Computers.
    https://doi.org/10.1007/978-3-319-96424-9
  - Li 2020, A quantum deep convolutional neural network for image
    recognition. https://doi.org/10.1088/2058-9565/ab9f93
  - Narayanan 2000, Quantum artificial neural network architectures and
    components. https://doi.org/10.1016/s0020-0255(00)00055-4
  - Aimeur 2006, Machine Learning in a Quantum World.
    https://doi.org/10.1007/11766247_37
  - Ruan 2017, Quantum Algorithm for K-Nearest Neighbors Classification
    Based on the Metric of Hamming Distance.
    https://doi.org/10.1007/s10773-017-3514-4
  - Aimeur 2007, Quantum clustering algorithms (ICML). ICML lists it as
    free, but its archived link no longer resolves; Sprint 10 read the
    2013 journal version. https://doi.org/10.1145/1273496.1273497
  - Duan 2020, A survey on HHL algorithm.
    https://doi.org/10.1016/j.physleta.2020.126595
  - Panella 2011, Neural networks with quantum architecture and quantum
    learning. https://doi.org/10.1002/cta.619
- Acceptance: the team lead's step first (the eight PDFs in `Papers\`,
  any file name; the team lead's files are never renamed). Then each
  paper's access points at its file; each is read and entered under F89's
  rules (quotes checked before any write, intake section 26); a paper
  still missing stays `seen` with that reason. These count toward F57.
- Hold checked 2026-11-05 (Sprint 16 Phase 1.2): no file saved into
  `Papers\` since 2026-11-01 is unnamed, so none of the 8 has arrived.
  Stays HOLD.
- Depends on: the team lead's downloads

### Carded during Sprint 13 (2026-10-26 to 2026-10-28)

**F114. Read in full the new papers (Papers folder, Christophe Pere's list) and every paper on the one ranked list, 60 per sprint, books excluded (no estimate: as long as the reads take) Priority 10** (NEW 2026-10-26, team lead at Sprint 13 Task G: "pause after the 5 current agents complete and backlog the remaining for the next sprint"; F95 and F98 folded in, books moved to F138, team lead 2026-11-05; F57 folded in, 60 per sprint, team lead 2026-11-25)
- **Changed 2026-11-25 (team lead, Sprint 19 q1, q2, q5, q6, q7; the
  card text was updated 2026-12-01, Sprint 20 Phase 1.2).** F57 is folded
  into this card, and its card is removed:
  - **One list** (q1, q6 = a): F57's never-read papers and the 306 papers
    read only in part joined the ledger as one-paper groups.
    `python scripts/reading_list.py` prints every ledger paper not read
    in full, with what it needs and where its copy is. It is computed
    each time, never kept by hand.
  - **Order** (q5 = b): steps (1) to (3) below first, then F57's ranking
    across the whole list: context (`hsbc-2026`, the Dirac platforms,
    `qml`, `qc`, `ml`, `world`, `method`), then citation count (most
    cited first; no count last), then record id. The counts are saved in
    `manifests/sprint19_reading_ranking.json`, never in the store.
  - **Size** (q2): 60 papers per sprint, all with a copy that can be
    read. A paper with no copy is noted and the next one is taken.
  - **New `seen` papers** (q7 = a): at each release, the papers that
    intake entered at `seen` since the last release join the ledger.
  - The papers with no citation count are F160's (q5 = b).
- **Snapshot as of 2026-12-01** (Sprint 20 Phase 1.2, after Sprint 19's
  60): 1,250 papers on the list are not read in full. 942 of them were
  read in part, 28 have no citation count, and 299 have no local copy.
  No new `seen` paper is outside the ledger: the 190 `seen` records
  outside it are 173 GitHub repositories, 6 withdrawn and 2 retracted
  papers, 2 books (F138) and F90's 7. The top 8 are QCi web pages read in
  part; 4 of them are Sprint 19's partial reads, whose missing parts are
  figures held as remote images.
- **Snapshot as of 2026-12-08** (Sprint 20 Task A, after both applies):
  `python scripts/reading_list.py` lists 1,190 papers not read in full
  (1,250 less Sprint 20's 60). 882 were read in part, 26 were read in an
  earlier sprint but their groups never applied, 21 have no citation
  count, and 3 have no local copy. The top paper is g853, a QCi page that
  Sprint 19 read in part (its missing parts are figures held as remote
  images).
- **Snapshot as of 2026-12-09** (Sprint 21 Phase 1.2): step (1), no PDF
  saved into `Papers\` after 2026-12-01. Step (2), the list moved from
  24853a7acb to bc7e127e19 (2026-12-07) and adds 4 papers, none in the
  store: arXiv 2612.01736 (Dunjko, "On Benchmarking Quantum Algorithms
  Without Quantum Computers"), 2612.02404 (Kurkin, Molteni and Dunjko, on
  understanding quantum advantage in generative modeling),
  2612.06245 (Montgomery and Johri, "Interpretability in Quantum Machine
  Learning") and 2612.07237 (Lee and Kim, "Quantum Kernel Methods for
  Functional Data"). The list is unchanged otherwise: g853 first.
- **Snapshot as of 2026-12-13** (Sprint 21 Task B, after both applies):
  the 60 papers (the 4 list papers and places 6 to 63) read in full,
  reviewed and applied in one run: 4,122 new assertions (1,399 HIGH,
  2,723 LOW), 54 updated, 23 certainty changes applied as recommended
  (Sprint 21 q9 to q13). `python scripts/reading_list.py` lists 1,134
  papers not read in full (1,190 plus the 4 list papers, less the 60):
  826 read in part, 26 read but never applied, 282 never read. The top
  paper is still g853 (skipped, section 86's reason), then the three
  F144 reader files written and not applied (g230 twice, g156).
  INTAKE_WORKFLOW.md section 89.
- **Snapshot as of 2026-12-29** (Sprint 22 Phase 1.2): step (1), the
  only PDFs saved into `Papers\` after 2026-12-09 are the 4 list papers
  Sprint 21 read (Dunjko, Kurkin, Lee, Montgomery), so none is new. Step
  (2), the list is still at bc7e127e19 (2026-12-07): no new paper.
  `python scripts/reading_list.py` lists 1,134 papers not read in full,
  unchanged since 2026-12-13; g853 first, then perlin, pelofske and
  herbert (written, not applied). F169's 9 and F170's 21 papers are read
  under this card's rules on their own cards.
- **Changed 2026-11-05 (team lead, Sprint 16 scope selection)**: "combine
  F95 and F98 into F114 and default to 30 total papers per sprint (but
  only 20 for this sprint in order to test out the new reading updates)
  and update so that it no longer includes reading books". So:
  - **Size**: 30 papers per sprint by default, all sources together;
    Sprint 16 reads 20. A paper read here is not read again by F57.
  - **Order in each release**: (1) every PDF in `Papers\` (and its
    subfolders) that no record's `access` names, matched to a record by
    DOI or arXiv id first so a paper already stored is linked, not entered
    twice, then entered through the intake door (was F95); (2) every paper
    Christophe Pere's list (github.com/Christophe-pere/Roadmap-to-QML,
    GitHub REST, read only) added since the commit the last release
    recorded, matched the same way, with the new commit recorded (was F98);
    (3) the Task G ledger in ledger order. A paper that cannot be entered
    or read keeps its reason.
  - **Named papers and new list papers count inside the 30** (team lead,
    2026-11-05, Sprint 16 plan Q1 = 1 and Q2 = 2: "next sprint the will be
    included in F114"). A paper the team lead names for reading is read
    in F114's next release, after the list's new papers and before the
    ledger, not in F57's. Sprint 16's 20: the 6 new list papers, the 2
    named papers, then 12 from the ledger.
  - **The team lead's files** in `Papers\` are never renamed or moved.
  - **The hand-download list** (team lead, 2026-10-22: "Keep an on going
    list of these in relative priority order"): computed by
    `python scripts/hand_download_list.py`, never kept by hand, shown by
    the `hand-download-list` skill. A listed paper the team lead saves into
    `Papers\` is caught by step (1). 53 records on 2026-11-05.
  - **Books are excluded** and read under F138 instead. A book is a whole
    book or monograph (an ISBN, a whole-book DOI such as
    `10.1007/978-...` with no chapter suffix, or a monograph series such
    as Foundations and Trends) or a textbook. A thesis, a review article
    and a chapter in conference proceedings are papers.
  - **Last snapshots of F95 and F98 (2026-11-05)**: `Papers\` holds 386
    PDFs; 165 are named by no record's `access`, all Task G downloads that
    this card's ledger names; no unnamed file was saved after 2026-11-01.
    The list moved from ea6f42a7c0 to 399b022651 and adds 6 papers, none
    in the store: arXiv 2610.42029, 2611.00303, 2611.00272 and 2611.05079,
    and the Quantum journal papers q-2026-10-20-2239 and
    q-2026-10-29-2256. The F95 and F98 cards were removed on 2026-11-05;
    their histories are in git (last at 3a08106).
- Acceptance per release: every new PDF in `Papers\` and every new paper
  on the list linked, entered or given a reason, and the list's commit
  recorded; the release's papers read in full, reviewed and applied; a
  paper without a copy on the hand-download list with its reason; no book
  read; the counts before and after; a second apply writes nothing.
- Phase: Sourcing / extraction
- Value: finishes F113. **Snapshot as of 2026-10-26**: 287 groups, 1,430
  records, in `manifests/sprint13_g_ledger.json`, none read by a
  Sprint 13 reader.
- Platform: Sprint 13 Task G's (F113, pruned 2026-10-29 after its groups
  g001 to g042 shipped; its card is in git at 83b2e99):
  `manifests/sprint13_g_reads/READER_PROMPT.md` (with its "Progress and
  restart" section), up to 5 first-pass readers, the coordinator review
  of each group, and `scripts/full_read_apply.py` for the apply with
  its verified backup (it stops if a read row would be rewritten, unless
  `--update-reads` is named)
- What a full read is (carried from F113): every section, appendix and
  proof. Each theorem is entered with its statement and conditions
  quoted. No cap on assertions. Each record's stored assertions are given
  to its reader: each is confirmed, corrected, widened or narrowed from
  the whole paper, and new ones are added.
- The ledger's own acceptance (from 2026-10-26): for groups g043 to g329, every record with a copy read in
  full, its `paper_reads` row `full`, its assertions updated or added
  under the grading rules; every record without a copy listed with its
  reason and on the hand-download list; the counts before and after;
  each group's reader file and review committed under
  `manifests/sprint13_g_reads/` and `manifests/sprint13_g_reviews/`; a
  second apply writes nothing.
- Depends on: none now (F113's groups g001 to g042 were applied in Sprint
  13); the 302 results already fetched are F117's
- **Cloud reads, 2026-10-26 to 2026-10-27** (team lead: "q2 1"): papers
  read one per Claude Code cloud session by `scripts/f114_cloud.py`,
  results held outside the repository until the coordinator review.
  Stopped 2026-10-27 at 11:30am when the $246 of cloud credit reached $0
  (team lead: "Can stop sending more papers and backlog the remainder for
  next sprint"). **Snapshot as of 2026-10-27**, of the 1,430 records:
  - 302 results fetched, each on its branch `cloud/f114/<record>` and
    saved outside the repository, every one passing
    `scripts/sprint13_g_check.py` against its PDF; groups g043 to g102
    hold 58 groups read whole. None is reviewed or applied yet.
  - 3 kept unread: udaru-2025-qml-credit-risk (below);
    abbas-2020-power-quantum-neural-networks (three sessions pushed
    nothing); boyd-2004-convex-optimization (team lead: "keep it as unread
    until next sprint"; its session labeled the read full but read 714 of
    715 page segments, took nothing from Appendices A and C, and only
    sampled the examples, exercises and figures). To finish it (team
    lead, 2026-10-27: "is it possible to send the current results and
    ask it to complete the read?"): yes. Its 184 assertions and 3
    verdicts move from `done/` to `partial/` on its branch, with a
    `progress.json` note naming each part not yet read; a new session
    resumes from them, under the prompt's "Progress and restart", and
    adds to them instead of starting over.
  - 1,126 never sent: they stay in this card for the next sprint.
  - **Finding for the coordinator review:** a cloud reader can label a
    read "full" while saying elsewhere that it sampled, and the check
    passes it, because the check sees only an empty `not_read`. Each
    result's own summary is read against its `read_extent` before it is
    applied.
- **Unread, 2026-10-27 (team lead: "mark udaru-2025-qml-credit-risk as
  unread")**: its PDF (`Papers\QML Quantum Machine Learning For Credit
  Risk -A Next-Generation Approach To Risk Assessment 202511.pdf`, group
  g076) holds page images only; pdftotext gives 10 empty pages. Three
  cloud sessions got no text, and none pushed a result. It has no
  `paper_reads` row and keeps none until F115 gives it a text layer.
- **Snapshot as of 2026-11-01** (Sprint 15 Phase 1.2, after F114's first
  release shipped in Sprint 14 with F117): of the 1,430 records in groups
  g043 to g329, 339 have a `full` read row dated 2026-10-26 or later;
  1,091 do not, in 227 groups. The 1,091 include the 18 papers the team
  lead kept out at Sprint 14 Manual Validation (Q2 = 1), the 8 records
  left unread in reviewed groups (F125), udaru-2025-qml-credit-risk (F115)
  and the records never sent. The cloud credit that ran Sprint 13's 302
  reads is spent; a release now runs on local readers (up to 5) unless
  the team lead funds the cloud path again. Sprint 14's local rate: 50
  papers inside a 744-minute sprint with review and apply.
- **Snapshot as of 2026-11-05** (Sprint 16 Phase 1.2, after Sprint 15's
  100 and F133's 100 from the ledger): of the 1,430 records, 538 have a
  `full` read row dated 2026-10-26 or later; 892 do not, in 190 groups.
  Sprint 15's local rate: 200 records (47 groups) read whole with
  figures and OCR pages, reviewed and applied in a sprint of about 5
  days.
- **Snapshot as of 2026-11-07** (Sprint 17 Phase 1.2, after Sprint 16's
  20): of the 1,430 records, 550 have a `full` read row dated 2026-10-26
  or later; 880 do not, in 187 groups. Sprint 16's rate (telemetry):
  20 papers, 531 pages, 397 reader minutes and 129 reviewer minutes,
  read, reviewed and applied in about 2 days.
- **Snapshot as of 2026-11-13** (Sprint 18 Phase 1.2, after Sprint 17's
  10 and the q20 split): the ledger holds 1,676 records in 515 groups
  (298 not started, 171 applied, 33 superseded, 13 read but not
  applied); 792 have a `full` read row, 884 do not, in 326 groups
  (corrected 2026-11-18 at Sprint 18 planning: the first figures, 725
  and 951, counted only read rows dated 2026-10-26 or later, which drops
  the full reads of groups g001 to g042 made before that date). Step (1): `Papers\` holds 172 PDFs that no record's `access`
  names; 171 are ledger downloads, and 1 is new
  (`2023_Huang_Noise-Resilient-Single-Pixel-Compressive-Sensing-with-Single-Photon.pdf`,
  saved 2026-11-07; it is the stored record
  `huang-2023-noise-resilient-single-pixel-compressive`, at `seen`, so it
  is linked, not entered). Step (2): the list moved from 399b022651 to
  7113ded1df (2026-11-10) and adds 3 papers: arXiv 2611.08461,
  2611.10105 and 2611.08821. Sprint 17's rate: 10 papers read, reviewed
  and applied by local readers inside Tasks A to F.
- **Snapshot as of 2026-11-24** (Sprint 19 Phase 1.2, after Sprint 18's
  30): the ledger holds 1,680 records in 513 groups; 822 have a `full`
  read row, 858 do not, in 302 groups. Step (1): `Papers\` holds 413
  PDFs; 145 are named by no record's `access`, and every one of them is a
  ledger download, so none is new. Step (2): the list moved from
  7113ded1df to 24853a7acb (2026-11-23) and adds 1 paper, not in the
  store: arXiv 2611.27815 (Srimahajariyapong et al. 2026, "Autonomous
  quantum machine learning via Riemannian gradient-based optimization").
  Sprint 18's rate: 30 papers in 28 groups read in full, reviewed and
  applied by local readers inside Tasks A to F (2,688 assertions
  entered).

### Carded during Sprint 19 (2026-11-25 to 2026-11-30)

**F157. Requote the 4,672 "held in part" HIGH items from their papers, and fix the few that say more than their paper (~45m a batch, about 10 sprints) Priority 30** (NEW 2026-11-28, Sprint 19 q9 = a, taken as recommended under the team lead's "do as recommended")
- Phase: Reading (beside F114, a share each sprint)
- Platform: `scripts/f153_triage.py` (source pass), a requote applier
  in the shape of `scripts/sprint19_f152_requotes.py`, and
  `scripts/f146_checks.py` (the re-run audit); Sonnet 5.5 subagents.
- Value: every HIGH item ends with quotes that hold it, so the quote
  audit can re-check the store at any time; the overstated values are
  found, not guessed.
- Evidence (`docs/INTAKE_WORKFLOW.md` section 84, a snapshot as of
  2026-11-28): of 100 sampled, 95 are short quotes on a value the paper
  states (95% interval 89% to 98%), 2 say more than the paper (1% to
  7%), 3 could not be told. F152 fixed 18 items this way in Sprint 19
  (section 83).
- How: source-pass runs as F153's pass 2 (`scripts/f153_triage.py
  source`), each item read against its paper; a proposal of added quotes
  per item, checked by `require_verbatim` before any write; a value that
  says more is cut to what the paper holds, or graded LOW with its
  reason; written as `scripts/sprint19_f152_requotes.py` does (added
  quotes, `sync_decided_assertion`, verified backup); F146's audit
  re-run on each batch, with its controls.
- Acceptance per batch: every requoted item "held" in the re-run audit;
  a second apply writes nothing; the count left recorded with its date.
- Depends on: nothing.
- **Batch 1, Sprint 20 (snapshot as of 2026-12-08,
  `docs/INTAKE_WORKFLOW.md` section 87)**: 470 drawn; 459 requoted, 6
  cut (q7), 4 held, 1 could not be told; 12 of the 38 "held" controls
  were not held and are fixed too (q8); the re-check held 442 of 459, and
  the 17 left were read again (q14: 14 requoted, 1 cut, 2 found held).
  Their re-check held 30 of 33; the 3 left rest on symbols the text
  layer drops (a lost "not in", a lost square root, a condition in
  symbols), which a quote cannot hold. About 4,200 of the 4,672 remain
  for later batches.
- **Batch 2, Sprint 21 (snapshot as of 2026-12-13,
  `docs/INTAKE_WORKFLOW.md` section 91)**: 470 drawn; 462 requoted, 5
  "value says more" (each with a cut), 2 could not be told, 1 held; 18
  of the "held" controls the readers called short, the coordinator
  agreeing. All 7 and the 18 go to the team lead. The re-check, by
  F167's stricter part-by-part prompt (not batch 1's prompt, so the two
  rates do not compare), held 394 of 462 (85.3%, 95% interval 81.8% to
  88.2%); 68 "held in part", 0 "not held". About 3,700 of the 4,672
  remain. The 68 stay as they are (Sprint 21 q8 = c, team lead
  2026-12-14): no later batch reads them again unless drawn anew.
- **Standing permission (team lead, 2026-12-14, Sprint 21 q4, q5 and
  q7)**: "you can make these changes per your recommendation without
  consulting me in the future". A batch's cut values (the value says
  more than the paper), its agreed short "held" controls, and a stored
  quote that is not verbatim in its source are written as recommended,
  after a verified backup, and reported, not asked.
- **From F167** (shipped Sprint 21 Task C; its card removed 2026-12-29
  and kept in git; snapshot as of 2026-12-12, intake section 90): the
  Sprint 18 audit called about 1 in 3 part-held values "held", so about
  2,015 to 3,456 of its 7,832 "held" items are in doubt. Section 90
  names them this card's work. None is drawn into a batch yet; a batch
  that draws from them is re-audited with F167's part-by-part prompt
  (`manifests/sprint21_f167/AUDIT_PROMPT.md`).

**F160. A citation count and an abstract for each paper on the list that has none, so it is ranked by relevance (~25m a sprint, 4 sprints) Priority 20** (NEW 2026-11-25, team lead at Sprint 19 q5 = b; carded 2026-12-01, Sprint 20 Phase 1.2, because Sprint 19 Task D step 5 did not write it)
- Phase: Sourcing / extraction (F114's ranking)
- Value: this prevents a relevant paper waiting at the bottom of F114's
  list only because no source gave it a citation count.
- Platform: `scripts/reading_list.py`,
  `manifests/sprint19_reading_ranking.json`, the paper's local copy or
  its landing page (read only); F57's old ranking process (its card in
  git before 2026-12-01).
- Team lead, 2026-11-25: "for all the papers with no abstracts and
  citations in order to relative prioritize - add a backlog item across
  4 sprints to read the abstract and citations (see the old F57 ranking
  process) and update the F114 list item with the updated priority."
- Snapshot as of 2026-12-01: 28 papers on the list have no count
  (OpenAlex and Semantic Scholar gave none). 19 have a local copy; 6 are
  never read. By context: 8 Dirac platform, 7 `qml`, 5 `ml`, 4 `qc`, 3
  `method` and 1 `platform:braket`.
- How: each sprint, about a quarter of them: the abstract read from the
  copy or landing page; the count from a named source (the paper's page,
  or a vendor page's own note that no count exists); both saved in the
  ranking manifest with the source and date, never in the store.
- Acceptance per sprint: each paper of the sprint's share has a count or
  a recorded reason why none exists; `reading_list.py` ranks it by the
  count; the number left recorded with its date.
- **Share 1, Sprint 21 Task A (snapshot as of 2026-12-12)**: the first 6
  with no count in list order. OpenAlex, queried by DOI, now gives each a
  count: g853's QCi page 0 (the AIAA SciTech 2025 paper it links,
  doi:10.2514/6.2025-1107), Khan 2025 52 and Perrier 2021 77 (each arXiv
  DOI resolves to its journal version), and the three Zenodo code
  repositories 1, 5 and 0 (their own counts, not their papers'). Each
  abstract is saved beside its count, except VQE_Tetris, whose Zenodo
  record has none. 15 papers on the list still have no count.
- Depends on: nothing.

**F161. Check the 27 Sprints 9 to 11 results stored LOW as "an empirical result" that a classifier called theoretical or mixed (~60m) Priority 50** (NEW 2026-10-25, Sprint 13 Task F, INTAKE_WORKFLOW.md section 49; held on F57's card until 2026-12-01, carded on its own when F57 was removed)
- Phase: Store (grade reasons)
- Value: this prevents a proved result keeping the reason "an empirical
  result", which tells a reader it was measured when it was derived.
- Platform: `store/grading.py`, `sync_decided_assertion`, a verified
  backup; the Sprint 13 classifier's output.
- Evidence: the classifier read the 499 LOW assertions from Sprints 9 to
  11 stored as "an empirical result" and proposed 13 as theoretical and
  14 as mixed (snapshot as of 2026-10-25). The coordinator has checked
  none of them. Sprint 13 corrected Sprint 12's 29 the same way (section
  49). Some of the 27 may have been re-read in full since; the check
  skips those.
- Acceptance: each candidate's quotes read by the coordinator; each
  confirmed one stores a theoretical result's reason with its cause,
  through a correction that keeps the earlier live tests holding; a
  second apply writes nothing.
- Depends on: nothing.

**F162. Give the 173 GitHub repository records at "seen" a reason: a code repository's claims are read from its paper (~30m) Priority 50** (NEW 2026-12-01, team lead at Sprint 20 Phase 1.4, q2 = a)
- Phase: Store (paper dispositions)
- Value: every record at `seen` has a card or a stated reason, so the
  count of records still to read has a true end.
- Platform: `paper_fields.disposition`, a write-shaped script that runs
  dry by default, a verified backup.
- Snapshot as of 2026-12-01: 173 GitHub repository records at `seen`;
  161 say "released with" a named paper; 12 are other code repositories
  (Cycorp archives, MerLin, a Common Lisp port, blog companions).
- How: each of the 161 gets the reason "a code repository; its claims are
  read from its paper", naming its paper. The 12 others are listed for
  the team lead to decide one by one.
- Acceptance: the 161 carry the reason and name their paper; the 12 are
  decided; a second apply writes nothing.
- Depends on: nothing.

### Carded during Sprint 20 (2026-12-03 onward)

**F166. The agreement map on the pairs F165 keeps (~60m of coordinator checking per 10 runs; the number of runs is set by F165) Priority 40** (NEW 2026-12-08, Sprint 20 q6, team lead: "also card c"; made to depend on F165 by q15, taken as recommended)
- Phase: Reading (cross-paper analysis)
- Value: agreement and conflict between papers that word one finding
  differently, judged by subagents, with the q12 rule's upgrades
  (Sprint 18: LOW to MODERATE, MODERATE to HIGH, for an independent
  "supports" pair where each side rests on an experiment or a proof).
- Platform: `scripts/f146_checks.py map`, `check`; Sonnet 5.5 subagents.
- Size: set from F165's measured threshold, and decided by the team lead
  before any run. Not stated here: without F165, the full nearest-neighbor
  set is 39,349 pairs (about 394 runs, about 28 subagent hours, q6).
- Acceptance: every run checked by `f146_checks.py check`, controls
  right; any upgrade only after a dated ADR-0004 amendment adds the q12
  rule's grading path (F154's card named it; that card is in git before
  2026-12-09), written through `sync_decided_assertion` with a verified
  backup.
- First step (added 2026-12-26, the Copilot review of PR #206; intake
  section 92): F165 scored each pair in one orientation, set by the
  ids. Score both orientations, keep the higher score, and measure the
  recall on the 24 again before a threshold is chosen (about 118 more
  minutes of CPU, the F154 venv). F165's forecast may change with it.
- F165's result (shipped Sprint 21 Task E; its card removed 2026-12-29
  and kept in git; snapshot as of 2026-12-13, intake section 92): at a
  rerank score of 4 or more, 24,256 pairs, 97 of 300 judged related;
  about 243 runs and 40 subagent hours. At 6 or more, 3,110 pairs, about
  5.2 subagent hours.
- Depends on: F165 (shipped in Sprint 21).

F168 (check the 2 local source copies whose SHA-256 changed) was carded
2026-12-13 as Sprint 21 q14's recommendation and withdrawn 2026-12-14 at
the team lead's answer, q14 = c ("leave it"). Its number is not reused;
the card text is in git.

**F169. Read the 10 papers the Sprint 21 q9 proofs take a step from (~150m [no-history]) Priority 10** (NEW 2026-12-14, team lead at Sprint 21 Manual Validation: "q9. c and target the unread papers for the next sprint")
- Phase: Sourcing / extraction (F114's reads)
- Value: 7 stored HIGHs (kept HIGH as stored, q9 = c) each rest on a
  step their own paper takes from another paper. Reading those papers
  puts the step itself in the store, with its own quote and grade.
- Platform: F114's reader, review and apply
  (`manifests/sprint21_f114_reads/READER_PROMPT.md`,
  `scripts/f117_review.py`, `scripts/full_read_apply.py`); a local copy
  or the hand-download list for each paper.
- The papers, from each source's reference list (snapshot as of
  2026-12-14):
  - `shallow-circuit-learning-poly-time` (Huang 2024, [84]): Huang,
    Kueng and Preskill, "Predicting many properties of a quantum system
    from very few measurements", Nature Physics 16 (2020). Not in the
    store.
  - `vqc-qsvm-solve-k-forrelation` (Jager 2023, [26]): Aaronson and
    Ambainis, "Forrelation: A problem that optimally separates quantum
    from classical computing", SIAM J. Comput. 47(3) (2018). Not in the
    store.
  - `hva-local-hamiltonian-gradients-not-exponentially-small` (Park
    2024, [48]): Kuwahara, Mori and Saito, "Floquet-Magnus theory and
    generic transient dynamics in periodically driven many-body quantum
    systems", Annals of Physics 367 (2016). Not in the store.
  - `qelm-exponential-concentration` (Xiong 2024, [30]): Thanasilp,
    Wang, Cerezo and Holmes, "Exponential concentration and
    untrainability in quantum kernel methods" (arXiv:2208.11060).
    **Already read** (`thanasilp-2024-exponential-concentration-quantum-kernel-methods`,
    tier read): check the lemma Theorem 6 uses against its assertions;
    no new read.
  - `pqc-can-fit-arbitrary-labels-theorem` (Gil-Fuster 2024, [94]):
    Mottonen, Vartiainen, Bergholm and Salomaa, "Transformation of
    quantum states using uniformly controlled rotations"
    (quant-ph/0407010, 2004). Not in the store.
  - `qrc-dissipation-universality-proof` (Sannia 2024, [36], [100],
    [101], [102]): Chen and Nurdin, "Learning nonlinear input-output
    maps with dissipative quantum systems", QIP 18.7 (2019); Chen,
    "Nonlinear Convergent Dynamics for Temporal Information Processing
    on Novel Quantum and Classical Devices", PhD thesis, UNSW (2022);
    Nigro, "On the uniqueness of the steady-state solution of the
    Lindblad-Gorini-Kossakowski-Sudarshan equation", J. Stat. Mech.
    (2019); Grigoryeva and Ortega, "Universal Discrete-Time Reservoir
    Computers with Stochastic Inputs and Linear Readouts Using
    Non-Homogeneous State-Affine Systems", JMLR 19 (2018). None in the
    store.
  - `quantum-perceptron-universal-approximator` (Torrontegui 2019, [43]):
    Cybenko's universal approximation theorem, as the reviewer names it
    (Cybenko 1989); the entry was not found in the text layer of the
    local copy, so the reference is checked on the rendered page first.
    Not in the store.
- How: enter each paper (local copy, or the hand-download list where no
  free copy exists), read it in full under F114's rules (no budget),
  then re-read each of the 7 HIGHs against the step its paper takes.
- Acceptance: each of the 9 new papers read and applied, or named on the
  hand-download list with its reason; the Thanasilp check recorded; each
  of the 7 HIGHs carries a note naming the read of its step and what it
  found.
- Depends on: nothing.

**F170. Read the papers and sources the team lead named on 2026-12-15: 20 new papers, 1 full read brought forward, 3 other new sources (~400m [no-history]) Priority 10** (NEW 2026-12-15, team lead: "please add these papers to be read in the next sprint", then "These as well", and "can you find papers from this interaction and add them (only if not already in the papers we have)")
- Phase: Sourcing / extraction (F114's reads)
- Value: QAOA and quantum optimization work by Maxime Dupont and
  co-authors (Rigetti), and IonQ's quantum fine-tuning, quantum feature
  and distributed QAOA papers. These are near the HSBC fraud use, which
  hsbc-qfraud-phase2 consumes.
- Platform: `scripts/intake.py` for each new paper (each has a free
  arXiv copy); F114's reader, review and apply
  (`manifests/sprint21_f114_reads/READER_PROMPT.md`,
  `scripts/f117_review.py`, `scripts/full_read_apply.py`).
- The papers. Each identity was resolved 2026-12-15 from the arXiv
  abstract page, the arXiv API's journal_ref, or Crossref (snapshot as of
  that date). The team lead's list was partly an OCR text; three items
  were resolved by inference, and are marked so:
  - Dupont, Didier, Hodson, Moore and Reagor, "An entanglement
    perspective on the quantum approximate optimization algorithm",
    PRA 106, 022423 (2022), arXiv:2206.07024 (given as "PRA 706 022423").
  - Dupont, Didier, Hodson, Moore and Reagor, "Calibrating the classical
    hardness of the quantum approximate optimization algorithm",
    PRX Quantum 3, 040339 (2022), arXiv:2206.06348.
  - Dupont and Sundar, "Extending relax-and-round combinatorial
    optimization solvers with quantum correlations", PRA 109, 012429
    (2024), arXiv:2307.05821 (posted 2023). **Inferred** from "PRA 012429
    (2023)": no volume was given; PRA 107 and 108 article 012429 are
    other authors' papers, and this is the only Dupont paper with that
    article number.
  - Azses, Dupont, Evert, Reagor and Dalla Torre, "Navigating the
    noise-depth tradeoff in adiabatic quantum circuits", PRB 107, 125127
    (2023), arXiv:2209.11245 (given as "RRB 107, 725127").
  - Maciejewski, Bach, Dupont, Lott, Sundar, Bernal Neira, Safro and
    Venturelli, "A multilevel approach for solving large-scale QUBO
    problems with noisy hybrid quantum approximate optimization", IEEE
    HPEC 2024, DOI 10.1109/HPEC62836.2024.10938438, arXiv:2408.07793
    (matched by title and authors).
  - Dupont, Sundar, Evert, Bernal Neira, Peng, Jeffrey and Hodson,
    "Benchmarking quantum optimization for the maximum-cut problem on a
    superconducting quantum computer", PR Applied 23, 014045 (2025),
    arXiv:2404.17579.
  - Dupont, Oberoi and Sundar, "Optimization via quantum
    preconditioning", PR Applied 24, 044013 (2025), arXiv:2502.18570.
  - Sundar and Dupont, "Qubit-efficient quantum combinatorial
    optimization solver", PR Applied 25, 034071 (2026), arXiv:2407.15539.
    **Inferred** from "PRApplied 25, 034077 (2026)": no 034077 record
    exists in Crossref, and the OCR text reads "1" as "7" in two other
    items.
  - Dupont, Sundar and Gowrishankar, "Self-consistent mean-field quantum
    approximate optimization", arXiv:2603.09838 (2026).
  - Ramesh, Sundar, Dupont and Bernal Neira, "Quantum preconditioning for
    constrained optimization problems", arXiv:2608.28842 (2026).
  - Dupont and Sundar, "Parisi energy before Parisi geometry in the
    quantum approximate optimization algorithm", arXiv:2611.23645 (2026).
    **Inferred** from the fragment "1.23645": the only Dupont arXiv id
    that ends so.
  - Cruz Serrallés, Ogunkoya, Kürkçüoğlu, Bornman, Tubman, Grassellino,
    Zorzetti and Lattanzi, "Efficient floating-point arithmetic on
    fault-tolerant quantum computers", arXiv:2510.20145 (2025).
  - Leclerc et al. (36 authors, Pasqal), "One-to-one quantum simulation
    of a frustrated magnet with 256 qubits", arXiv:2603.20372 (2026).
  - Suresh, Courtney, Tao and Cao, "Formally verified harness for Shor's
    order finding algorithm with O(n^(2+epsilon)) gate cost",
    arXiv:2611.20342 (2026).
  - "Measuring accuracy and energy-to-solution of quantum fine-tuning of
    foundational AI models" (IonQ), arXiv:2605.02798 (2026).
  - "Towards scaling quantum fine-tuning of foundational time series
    models for classification" (IonQ), arXiv:2609.05408 (2026).
  - Iaconis, Ray, Sekwao, Girotto and Roetteler, "Practical quantum
    topological data analysis with applications to high-dimensional
    feature extraction and time series analysis", arXiv:2607.27206
    (2026).
  - Kim et al. (ORNL, University of Tennessee, NVIDIA, IonQ), "DQAOA-GPT:
    AI-accelerated distributed quantum optimization for combinatorial
    problems", arXiv:2607.20225 (2026).
  - Flores-Garrigós et al., "Quantum feature selection with higher-order
    binary optimization on trapped-ion hardware", arXiv:2604.26834.
    **Already in the store**
    (`flores-garrigos-2026-quantum-feature-selection-higher-order`, 4
    assertions, local copy in QMLPapers); its F114 full read (group g738)
    has not run. This card brings that read forward; no new intake.
  - Kim, Mei, Girotto, Yamada and Roetteler, "Quantum large language
    model fine-tuning", arXiv:2504.08732. **Already read in full**
    (`kim-2025-quantum-large-language-model-fine`, F114 group g177): no
    new read. It is listed here only because the team lead named it.
- The second list ("These as well", 2026-12-15), resolved the same day:
  - Domingo, Tarpanov, Senokosov and Sagingalieva (EigenOrbit),
    "eigenkit: A provider-neutral quantum computing library",
    arXiv:2611.02979 (2026). New paper.
  - `github.com/eigenorbit/eigenkit` (Apache-2.0; its README asks for
    arXiv:2611.02979 as the citation). New repository source.
  - `lnkd.in/p/e9PSKgqS`: J. Mancilla Montero's LinkedIn post on eigenkit
    (simulator and hardware benchmark figures; "Code and paper in the
    comments"). New reference source, transcribed by hand as
    `mancilla-2026-linkedin-merlin-reproduces-18-qml-papers` was.
  - `zenodo.org/records/19069313`: M. Wang (UCL),
    "Quantum_Informed_Machine_Learning_for_Chaotic_Systems_with_Practical_Advantage_Code",
    software, MIT, DOI 10.5281/zenodo.19069313 (2026-03-17). It is the
    code of arXiv:2507.19861, which is already read
    (`wang-2026-quantum-informed-machine-learning-predicting`). New code
    source, linked to that paper; no new paper read.
  - Already in the store, no new work: arXiv:2602.11092
    (`notton-2026-merlin-discovery-engine-photonic-hybrid`, read);
    `lnkd.in/p/es-nvegJ`
    (`mancilla-2026-linkedin-merlin-reproduces-18-qml-papers`, read);
    `github.com/merlinquantum/merlin` (`merlinquantum-merlin-github-repo`,
    tier seen).
- From the team lead's Copilot exchange (randomness, QBoost and few
  training data in QML), 21 papers were named. 20 are already in the
  store, all at tier read (checked 2026-12-15 by title and arXiv id,
  for example `aaronson-2023-certified-randomness-quantum-supremacy`,
  `caro-2022-generalization-quantum-machine-learning-few`,
  `neven-2012-qboost-adiabatic-quantum-optimization`,
  `loke-2026-cvqboosting-fraud-detection-smu`). One is new:
  - Oh and Kais, "Comparison of quantum advantage experiments using
    random circuit sampling", PRA 107, 022610 (2023); arXiv:2211.13267,
    posted as "Race for quantum advantage using random circuit
    sampling". New paper; the arXiv-to-journal match is from the
    authors' Purdue publication list, and is confirmed at intake.
- How: enter the 20 new papers from arXiv (none has a local copy as of
  2026-12-15), read each in full under F114's rules (no budget), and
  read g738 in full. Enter the eigenkit repository, the eigenkit
  LinkedIn post and the Zenodo code record through `scripts/intake.py`.
  The author lists not yet copied above are taken from each paper at
  intake.
- Acceptance: 20 new papers entered, read and applied; g738 read and
  applied; the 3 other sources entered; each of the three inferred
  identities, and the Oh and Kais title match, confirmed against the
  paper's own journal reference at intake, or reported to the team lead
  if it does not match.
- Depends on: nothing. The estimate is F169's rate (about 17m a paper)
  times 21 reads, plus intake.

**F171. One tool for a team lead's regrade at Manual Validation (~90m [no-history]) Priority 40** (NEW 2026-12-26, Sprint 21 retrospective i3, applied as recommended)
- Phase: Process (the apply path)
- Value: a Manual Validation answer that regrades confirmed rows the
  apply does not rewrite is written in minutes, by one tested path,
  without a new script and test each sprint.
- Platform: `store.ingest.sync_decided_assertion`, `require_verbatim`,
  `backup_before_write`; the pattern of `scripts/sprint18_q7_grades.py`
  and `scripts/sprint21_mv_q9_grades.py`.
- How: one script reads a small JSON file (record id, certainty, reason,
  the decision and its date) and writes certainty and its reason only,
  after a verified backup, with each reason's quotes checked; a dry run
  by default. The three one-off scripts stay as history.
- Acceptance: the script and its test, proven red by injection; Sprint
  21's q9 rows written by it to a copy of the store match what
  `sprint21_mv_q9_grades.py` wrote.
- Depends on: nothing. Evidence: three one-off scripts in three sprints
  (`sprint17_q29_q31_grades.py`, `sprint18_q7_grades.py`,
  `sprint21_mv_q9_grades.py`), each with its own test.

**F172. Read the paper the team lead named on 2027-01-01: DeepMind's formally verified quantum programs, and enter its Lean repository (~40m [no-history]) Priority 10** (NEW 2027-01-01, team lead at Sprint 22 Phase 1.4: "add fro this sprint new qml paper - https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification")
- Phase: Sourcing / extraction (F114's reads)
- Value: this enables the store to hold a verified-by-proof result on
  quantum algorithm cost (Lean-checked programs found by AI agents), next
  to F170's formally verified Shor harness (arXiv:2611.20342).
- Platform: `scripts/intake.py`; F114's reader, review and apply
  (`manifests/sprint21_f114_reads/READER_PROMPT.md`,
  `scripts/f117_review.py`, `scripts/full_read_apply.py`).
- Resolved 2027-01-01 from the blog page and the arXiv abstract page
  (snapshot as of that date):
  - Paper: Shirobokov, Jaderberg, Hristova, Tsoukalas, Bausch, Wieser,
    Heras, Rubin, Low, Racanière, Tomašev, Zhang, Watson, Khattar,
    Albarghouthi, Jain, Khan, Sarra, Senior, Broughton, Masoom, Boixo,
    Babbush, Chaudhuri and Kohli (Google DeepMind and Google Quantum AI),
    "Discovering formally verified quantum programs with AI",
    arXiv:2611.09822 (v1 2026-11-06, v3 2026-11-16), CC BY 4.0, no
    journal reference.
  - Blog: "Finding faster quantum algorithms with agents and formal
    verification" (2026-11-23, Shirobokov, Jaderberg and Babbush). A
    reference source; its figures are checked against the paper (the
    blog's "11.8x" fusion figure against the abstract's "12x").
  - Code: `github.com/google-deepmind/formal-quantum-computation` (the
    Lean library, problem specifications and verified solutions). New
    repository source; its claims are read from its paper (F162's rule).
  - None of the three is in the store (checked 2027-01-01 by arXiv id,
    title, author and repository name); no local copy.
- How: enter the paper from arXiv, the blog as a reference and the
  repository through `scripts/intake.py`; read the paper in full under
  F114's rules (no budget), every theorem and verified result with its
  statement quoted.
- Acceptance: the paper entered, read in full and applied; the blog and
  the repository entered; a second apply writes nothing.
- Depends on: nothing. The estimate is F169's rate (about 17m a paper)
  plus intake of three sources.

### Carded at Sprint 22 scope selection (2027-01-01)

**F173. F39 release for Sprint 22: verify the available models and update the model-assignment heuristics (~30m) Priority 70** (NEW 2027-01-01, the released copy of permanent item F39, selected by the team lead for Sprint 22)
- Phase: Process (recurring)
- Value: this prevents Sprint 22's readers and reviewers running on a
  model tier the heuristics name from a release before newer models
  existed.
- Platform: `.claude/model_assignment_heuristics.json`,
  `docs/SPRINT_PLANNING.md` (team roles table),
  `tests/test_model_assignment_heuristics.py`; Anthropic's models page.
- Snapshot as of 2027-01-01: the heuristics name claude-opus-5-5,
  claude-sonnet-5-5, claude-haiku-5-5 and claude-fable-5-1; this
  environment lists Opus 5.6, Sonnet 5.6 and Fable 5.2 (unverified until
  the release reads Anthropic's page).
- Acceptance: F39's "Acceptance per release", once: every tier's facts
  verified on Anthropic's pages that day; outcomes since the last
  release logged; each rule change names its evidence; its test proven
  red by injection.
- Depends on: nothing.

**F174. Questions, Decisions, Improvements and Requests: one method document, one register shape, a reply parser and a resume display (~360m [no-history]) Priority 20** (NEW 2027-01-01, team lead at Sprint 22 scope selection: "Please implement updates to Decisions, Improvements... as outlined in \"D:\Data\Temp\Downloads\IMPLEMENT_DECISIONS_AND_IMPROVEMENTS.v2.md\" with minor exceptions you propose for differences in this repository/solution/application")
- Phase: Process (decisions)
- Value: this enables a busy team lead to answer any open item in one
  line after a restart, with each item's evidence, value over 20 sprints
  and limits of approval in one reading, and keeps a lasting change's
  cause and prevention with it.
- Platform: a new `docs/DECISIONS_AND_IMPROVEMENTS.md` (the one
  authoritative method), `docs/SPRINT_RETROSPECTIVE.md` (its
  "Presenting improvements, questions and decisions" section becomes a
  pointer), `CLAUDE.md`, `docs/SPRINT_EXECUTION_WORKFLOW.md`,
  `docs/SPRINT_PLANNING.md`, the `backlog-refinement` skill,
  `.claude/hooks/block_procedural_question_stop.py`, a new
  `scripts/decisions_register.py`, the memory files on question shape.
- The source: the team lead's file
  `D:\Data\Temp\Downloads\IMPLEMENT_DECISIONS_AND_IMPROVEMENTS.v2.md`
  (352 lines, read 2027-01-01). Read only; never copied into this
  public repository, and its external example links are not carried.
- Scope: Decision (dN), Improvement (iN) and Request (rN) items, keys
  qualified by sprint (S22-d1); the register `SPRINT_N_DECISIONS.md`
  gains an index table, `### S22-d1` headings and END markers; the fixed
  option letters (a now, b backlog, c/d second approach, e to i other,
  j measure, k skip and track, l close); Y/N Assumptions; the value
  comparison over 20 sprints; Feasible and "Prepared and verified" notes;
  the accepted reply forms and the "Read as" echo; the resume display
  ("Blocks now", "Blocks later"); the statuses (Open, Answered,
  Implemented, Verified; Requested, Done, Verified; Deferred, Tracked,
  Skipped, Superseded, Withdrawn).
- Acceptance: the method document and its templates and local examples
  exist, linked from every entry point; the Stop hook accepts the new
  shape and still accepts the Sprint 19 to 21 q entries unchanged; a
  test for each case in the source's section 10 list, each new guard
  proven red by injection; the checks left to a person named.
- Depends on: nothing.

**F175. Backlog refinement: the whole backlog shown, execution groups, nine detail fields, a saved display and estimate anchors (~300m [no-history]) Priority 22** (NEW 2027-01-01, team lead at Sprint 22 scope selection: "Please implement updates to Backlog Refinement as outlined in \"D:\Data\Temp\Downloads\IMPLEMENT_BACKLOG_REFINEMENT.v2.md\" with minor exceptions you propose for differences in this repository/solution/application")
- Phase: Process (refinement)
- Value: this enables the team lead to change scope and priorities from
  one display, with the whole backlog and each item's readiness and
  dependencies in it, and gives estimates a measured base per task kind.
- Platform: `docs/BACKLOG_REFINEMENT.md`, the `backlog-refinement`
  skill, `docs/ALL_SPRINTS_MASTER_PLAN.md` (every open card),
  `tests/test_backlog_cards.py`, a new `scripts/refinement_display.py`
  check, a new estimate log and `scripts/estimate_anchors.py`.
- The source: the team lead's file
  `D:\Data\Temp\Downloads\IMPLEMENT_BACKLOG_REFINEMENT.v2.md` (247
  lines, read 2027-01-01). Read only; never copied into this repository.
- Scope: reconciliation reported before the candidates; the display in
  three parts (Recommendation in numbered execution groups, all backlog
  items, details with nine fields), saved to
  `docs/sprints/SPRINT_N_REFINEMENT.md`; placement rules; the
  always-included class; readiness states; the scope-reply forms
  ("approve 1-4", pasted lines); estimate anchors per task kind.
- Acceptance: the refinement document, skill and a local worked example;
  every open card carries the new fields; the display check and the
  estimate anchors with tests, each proven red by injection (the
  source's "Verify and hand off" list); the checks left to a person
  named.
- Depends on: F174 (its Decisions, Requests and resume display).

## Design documents governing this repository

- `docs/adr/0004-evidence-based-db.md` -- ACCEPTED, early-innovation, does NOT
  authorise implementation on its own
- `docs/adr/0005-reference-library.md` -- ACCEPTED, early-innovation, does NOT
  authorise implementation on its own
- `docs/INTAKE_WORKFLOW.md` -- how a source enters the store (Sprint 4 Task
  G, F25 C4/C5): one door for papers, repositories, references and books,
  `scripts/intake.py`, the bulk-manifest path, and the first-try check.
  Amended by dated section, never silently, once a choice has shipped records
- Both carry a six-question review due after roughly 20 papers are loaded.
  Revisions land as dated amendments at the bottom of each ADR, never as
  silent edits. **The checkpoint is DONE**: walked against the real store
  at 46 papers (Sprint 2 Task E, F75, shipped) -- ADR-0004 Amendment A4,
  ADR-0005 Amendment A1. Both amendments carry an explicit point-in-time
  qualifier (2026-09-18) since their counts are a snapshot, not a durable
  fact, in a document that does not permit edits in place.
