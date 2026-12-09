#!/usr/bin/env python3
r"""Sprint 20 Task D (F157, one batch): requote 470 of F146's "held in part" HIGH items from their papers, and name
each value that says more than its paper for sign-off (INTAKE_WORKFLOW.md section 87).

Sprint 19's F153 (section 84) read 100 of the 4,672 against their papers: 95 were quotes too short on a value the
paper states, 2 said more than the paper, 3 could not be told. This is the first tenth of the rest.

- `draw [--write]`: 470 items by `f153_triage.sample` (fixed seed SEED, spread across the audit's runs in proportion
  to each run's count). Left out: F153's 100 and its controls, the 2 computed Cyc values (F156), and any item the
  store has changed since the audit (no longer HIGH, or its value or quotes differ). Runs of 25, each with
  `f153_triage.source_controls`' three hidden controls (two "held" items, one value from another paper). Inputs in
  WORK\in\rNNN.json, written once; the controls' answers only in WORK\state.json.
- `verify <run>`: the reader's own check, the same for every item (never names a control): each answer's shape and
  each "quotes too short" item's quotes checked whole against the paper. From r011's successors on, readers run this.
- `check <run>`: the coordinator's check of a subagent's result, WORK\out\rNNN.json. Every class and why, the controls, and for each "quotes too
  short" item its new quotes added to the stored ones and the whole checked by `require_verbatim` against the
  paper's text, value included, exactly as `apply` will write it.
- `report`: the classes over every checked run, and each "value says more than the source" item with its why and
  any proposed cut, for the coordinator's sign-off and the team lead's decision. No such value is changed here.
- `apply [--apply]`: each checked "quotes too short" item's quotes added (`citation_context` only, F147's
  `sync_decided_assertion`); verified backup first; a second apply writes nothing.
"""
from __future__ import annotations

import importlib.util
import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from store import connect, resolvers, script_paths  # noqa: E402
from store.backup import backup_before_write  # noqa: E402
from store.ingest import sync_decided_assertion  # noqa: E402
from store.quotes import require_verbatim, source_text  # noqa: E402

import f153_triage as t  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

_spec = importlib.util.spec_from_file_location("q23", ROOT / "scripts" / "sprint17_q23_corrections.py")
q23 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q23)

WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f157")
SEED = "F157-sprint20-2026-12-04"
SIZE = 470
PER_RUN = 25
TODAY = "2026-12-04"
NOTE = (f"{TODAY} (Sprint 20 Task D, F157): quotes added that hold the value, after F146's audit found it held in "
        "part (INTAKE_WORKFLOW.md section 87); scripts/sprint20_f157_requotes.py")
SHORT, MORE = "quotes too short", "value says more than the source"


def f153_ids(f153: Path = t.WORK) -> set[str]:
    state = json.loads((f153 / "source_state.json").read_text(encoding="utf-8"))
    return {k for r in state["runs"].values() for k in [*r["items"], *r["controls"]]}


def unchanged(conn, x: dict) -> bool:
    """Still HIGH, and its value and quotes as the audit saw them."""
    row = conn.execute("SELECT r.value, r.certainty, f.citation_context FROM records r JOIN assertion_fields f "
                       "ON f.record_id = r.id WHERE r.id = ?", (x["id"],)).fetchone()
    return row is not None and row[1] == "high" and row[0] == x["value"] and (row[2] or "") == x["quotes"]


def pool(conn, skip: set[str]) -> tuple[dict[str, list[dict]], Counter]:
    left = Counter()
    out = {}
    for run, items in t.held_in_part().items():
        keep = []
        for x in items:
            why = ("F153" if x["id"] in skip else "computed" if x["id"] in resolvers.COMPUTED
                   else None if unchanged(conn, x) else "changed since the audit")
            if why:
                left[why] += 1
            else:
                keep.append(x)
        out[run] = keep
    return out, left


READER_FIELDS = ("id", "value", "quotes", "provenance")


def reader_item(x: dict, file: str) -> dict:
    """What a subagent is shown of an item: its own id, value, quotes and provenance, and the paper's file. Never
    `audit_why`: `f153_triage.source_controls` gives each "held" control the why of another item, and the r001 to
    r005 readers named that mismatch on every control (the controls could be told apart), so from r006 on no item
    carries it (Sprint 20 Task D, advisor review 2026-12-04)."""
    return {**{k: x[k] for k in READER_FIELDS}, "file": file}


def draw(args: list[str]) -> int:
    state_path = WORK / "state.json"
    if state_path.exists():
        raise SystemExit(f"REFUSED: {state_path} exists; a batch's inputs are never rewritten")
    conn = sqlite3.connect(t.STORE, uri=True)
    p, left = pool(conn, f153_ids())
    picked = t.sample(p, SIZE, SEED)
    chosen = {x["id"] for x in picked} | f153_ids()
    held = t.held_items()
    print(f"pool {sum(len(v) for v in p.values())} after leaving out {dict(left)}; drawn {len(picked)}")
    state = {"seed": SEED, "runs": {}}
    for i in range(0, len(picked), PER_RUN):
        run = f"r{i // PER_RUN + 1:03d}"
        ctl = t.source_controls(p, held, chosen | {c for r in state["runs"].values() for c in r["controls"]}, run)
        body = [reader_item(x, t.source_file(conn, x["id"]))
                for x in [*picked[i:i + PER_RUN], *(c for c, _ in ctl.values())]]
        body.sort(key=lambda x: t.sha(run, x["id"]))
        state["runs"][run] = {"items": [x["id"] for x in picked[i:i + PER_RUN]],
                              "controls": {k: want for k, (_, want) in ctl.items()}}
        print(f"{run}: {len(body)} items, {len(ctl)} hidden controls, "
              f"{sum(1 for x in body if not x['file'])} without a local file")
        if "--write" in args:
            src = WORK / "in" / f"{run}.json"
            src.parent.mkdir(parents=True, exist_ok=True)
            src.write_text(json.dumps({"run": run, "items": body}, indent=1, ensure_ascii=False), encoding="utf-8")
    if "--write" in args:
        state_path.write_text(json.dumps(state, indent=1), encoding="utf-8")
    else:
        print("DRY RUN: nothing written. Re-run with --write.")
    return 0


def requoted(conn, item: dict, r: dict, texts: dict[str, str]):
    """The assertion with its new quotes added, and the check that licenses the write (raises when it fails)."""
    a = q23.stored_assertion(conn, item["id"])
    if a.certainty != "high" or a.value != item["value"]:
        raise ValueError(f"{item['id']}: changed in the store since it was drawn")
    if not item["file"]:
        raise ValueError(f"{item['id']}: no local copy to check the quotes against")
    text = texts.setdefault(item["file"], source_text(item["file"]))
    a.citation_context = q23.with_added(a.citation_context, q23_cited(r["source_quotes"], r["anchor"]))
    return a, require_verbatim(a.id, a.citation_context, text, value=a.value)


def q23_cited(quotes: list[str], anchor: str) -> list[str]:
    for q in quotes:
        if '"' in q:
            raise ValueError(f"a quote holds a quote mark, which the quote pattern cannot parse: {q[:60]!r}")
    return [f'"{q}" ({anchor})' for q in quotes]


def problems(conn, given: dict, result, controls: dict[str, str], texts: dict[str, str]) -> list[str]:
    out = t.source_problems(given, result, controls)
    if out and out[0].startswith("the result is not"):
        return out
    items = {x["id"]: x for x in given["items"]}
    for k, r in sorted(result.items()):
        if k not in items or k in controls or not isinstance(r, dict) or r.get("class") != SHORT:
            continue
        if not isinstance(r.get("source_quotes"), list) or not r["source_quotes"] or not str(r.get("anchor", "")):
            out.append(f"{k}: '{SHORT}' needs source_quotes (a list) and an anchor")
            continue
        try:
            requoted(conn, items[k], r, texts)
        except ValueError as e:
            out.append(f"{k}: {e}")
    return [p for p in out if "needs the source_quote" not in p]


def _run_files(run: str) -> tuple[dict, dict, object]:
    given = json.loads((WORK / "in" / f"{run}.json").read_text(encoding="utf-8"))
    controls = json.loads((WORK / "state.json").read_text(encoding="utf-8"))["runs"][run]["controls"]
    result = json.loads((WORK / "out" / f"{run}.json").read_text(encoding="utf-8"))
    return given, controls, result


def check(run: str) -> int:
    given, controls, result = _run_files(run)
    conn = sqlite3.connect(t.STORE, uri=True)
    bad = problems(conn, given, result, controls, {})
    print("\n".join(bad + [f"{run}: {len(bad)} problems"]))
    return 1 if bad else 0


def reader_problems(given: dict, result, texts: dict[str, str], source=None) -> list[str]:
    """The check a reader runs (`verify`): the same for every item, so it never tells a control from an item. The
    shape of each answer, and each "quotes too short" item's quotes, the shown ones plus the new, checked whole by
    `require_verbatim` against the paper, with the value as shown. Before r011 a reader ran `check`, which names a
    control answered differently from its key; the r010 reader changed a control's class after seeing that line
    (Sprint 20 Task D, 2026-12-04)."""
    source = source_text if source is None else source
    out = [p for p in t.source_problems(given, result, {}) if "needs the source_quote" not in p]
    if out and out[0].startswith("the result is not"):
        return out
    for x in given["items"]:
        r = result.get(x["id"])
        if not isinstance(r, dict) or r.get("class") != SHORT:
            continue
        if not isinstance(r.get("source_quotes"), list) or not r["source_quotes"] or not str(r.get("anchor", "")):
            out.append(f"{x['id']}: '{SHORT}' needs source_quotes (a list) and an anchor")
            continue
        try:
            text = texts.setdefault(x["file"], source(x["file"]))
            require_verbatim(x["id"], q23.with_added(x["quotes"], q23_cited(r["source_quotes"], r["anchor"])), text,
                             value=x["value"])
        except ValueError as e:
            out.append(f"{x['id']}: {e}")
    return out


def verify(run: str) -> int:
    given = json.loads((WORK / "in" / f"{run}.json").read_text(encoding="utf-8"))
    result = json.loads((WORK / "out" / f"{run}.json").read_text(encoding="utf-8"))
    bad = reader_problems(given, result, {})
    print("\n".join(bad + [f"{run}: {len(bad)} problems"]))
    return 1 if bad else 0


def checked_runs() -> list[str]:
    """Every run whose result exists and passes its check, in order."""
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    conn = sqlite3.connect(t.STORE, uri=True)
    texts: dict[str, str] = {}
    out = []
    for run in state["runs"]:
        if (WORK / "out" / f"{run}.json").exists():
            given, controls, result = _run_files(run)
            if not problems(conn, given, result, controls, texts):
                out.append(run)
    return out


def report() -> int:
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    runs = checked_runs()
    classes = Counter()
    more = []
    for run in runs:
        given, _, result = _run_files(run)
        items = {x["id"]: x for x in given["items"]}
        for k in state["runs"][run]["items"]:
            classes[result[k]["class"]] += 1
            if result[k]["class"] == MORE:
                more.append((k, items[k]["value"], result[k]))
    n = sum(classes.values())
    print(f"{len(runs)} of {len(state['runs'])} runs checked; {n} items")
    for c in t.SOURCE_CLASSES:
        lo, hi = t.wilson(classes[c], n) if n else (0, 0)
        print(f"  {c}: {classes[c]} (95% interval {lo:.0%} to {hi:.0%})")
    for k, value, r in more:
        print(f"\n{k}\n  value: {value}\n  why:   {r['why']}" + (f"\n  cut:   {r['cut_value']}" if r.get("cut_value")
                                                                 else ""))
    return 0


def apply_(args: list[str]) -> int:
    apply = "--apply" in args
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    texts: dict[str, str] = {}
    _, DB_PATH, _ = script_paths(__file__)
    plan = []
    with connect(DB_PATH) as conn:
        for run in checked_runs():
            given, _, result = _run_files(run)
            items = {x["id"]: x for x in given["items"]}
            for k in state["runs"][run]["items"]:
                if result[k]["class"] == SHORT:
                    plan.append(requoted(conn, items[k], result[k], texts))  # every check before any write
    print(f"{len(plan)} assertions requoted and checked: every quote verbatim in its paper, every figure quoted")
    if not apply:
        print("DRY RUN: nothing written. Re-run with --apply.")
        return 0
    backup_before_write(DB_PATH, "Sprint 20 F157 requotes")
    written = 0
    with connect(DB_PATH) as conn:
        for a, verified in plan:
            changed = sync_decided_assertion(conn, a, verified, NOTE, TODAY, {"citation_context"})
            written += bool(changed)
    print(f"{written} written, {len(plan) - written} already as wanted")
    return 0


# The team lead's decisions of 2026-12-08 (docs/sprints/SPRINT_20_DECISIONS.md): q7 = a, the 6 values that say more
# than their papers take their cut values; q8 = a, the 12 controls the audit wrongly called "held" take their readers'
# requotes (11) or cut value (1); q14 = a, the 17 the re-check (F146's audit prompt) called "held in part" are read
# again (run s001) and take its requotes or cut values.
DECIDED_ON = "2026-12-08"
Q7 = ("f114-calibrated-plugin-misses-known-ceiling", "gqa-local-decoupling-condition", "gr-sequential-learning-50",
      "park-qmp-future-work", "qil-small-scale-limit", "uavqd-operator-pool")
Q8 = ("cha-multiqubit-single-parameter-scaling", "limit-data-and-code-availability",
      "gpsr-full-reconstruction-2r-plus-1", "bowles-entanglement-test-design", "setup-graphs-and-benchmarks",
      "hqnn-classical-branch-and-combination", "paoa-markov-flow-formalism", "def-qml-informal",
      "step-to-solution-definition", "qnn-nonlinearity-obstacle", "ghosh-compute-resources",
      "cerezo25-no-data-generated")
Q14_RUN = "s001"
HOLD = "quotes hold it"
# The coordinator's cut value where the reader's adds words of its own: s001's cut for fig3 added "(as the paper
# writes it, probably meaning QP-QUBO)", a guess the paper does not make; the cut is the paper's own sentence.
COORDINATOR_CUT = {"fig3-quantum-solver-is-simulated-annealing": (
    "The authors state that for QC-QUBO and QCP-QUBO in the algorithm performance comparison they use the CONFLICT "
    "formulation and the simulated annealing solver.")}
# id -> anchor: a cut whose quotes are its cut basis alone. f114-calibrated-plugin-misses-known-ceiling's stored
# quotes were checked with the markdown bold taken out ("markdown bold dropped", Sprints 12 and 13), so the raw text
# no longer holds them; its cut basis is copied from the raw text (the Phase 2 file is unchanged since its pinned
# commit 9cbe5ba, `git diff 9cbe5ba HEAD` empty, 2026-12-08) and holds the whole cut value.
CUT_QUOTES_ONLY = {"f114-calibrated-plugin-misses-known-ceiling": "BLUF, What ran, Results and Reading"}
# id -> {a reader's cut-basis passage: the coordinator's passages in its place}: r008's reader joined a bold heading
# and the next sentence across the "**" between them, which the raw text does not hold as one passage.
CUT_BASIS_FIX = {"f114-calibrated-plugin-misses-known-ceiling": {
    "The variant is worse on the two arms F108's plug-in passed. Two changes happened at once: the regularization "
    "and the smaller fitting set (75% of train). This run cannot separate them": [
        "The variant is worse on the two arms F108's plug-in passed.",
        "changes happened at once: the regularization and the smaller fitting set (75% of train). This run cannot "
        "separate them"]}}


def cut_basis(aid: str, basis: list[str]) -> list[str]:
    fix = CUT_BASIS_FIX.get(aid, {})
    return [q for b in basis for q in fix.get(b, [b])]
RECHECK = WORK / "recheck"
# The REQUOTE_MARK words ("quotes added that hold the value") keep an older applier from writing over these rows.
DECIDED_NOTE = (f"{DECIDED_ON} (Sprint 20 Task D, F157, the team lead's q7, q8 and q14 = a): the value cut to what the "
                "paper holds where it said more, and quotes added that hold the value (INTAKE_WORKFLOW.md section "
                "87); scripts/sprint20_f157_requotes.py")


def recheck_ids() -> list[str]:
    """The items F146's audit prompt still called "held in part" after the batch's apply (q14)."""
    runs = json.loads((RECHECK / "state.json").read_text(encoding="utf-8"))
    out = []
    for run, info in sorted(runs.items()):
        res = json.loads((RECHECK / "out" / f"{run}.json").read_text(encoding="utf-8"))
        out += [i for i in info["items"] if res[i]["verdict"] != "held"]
    return sorted(out)


def recheck(args: list[str]) -> int:
    """q14 = a: run s001, the 17 again as they stand in the store, each with the re-check's why (what its quotes
    leave out). No hidden controls: the coordinator checks all 17 against their papers."""
    src = WORK / "in" / f"{Q14_RUN}.json"
    if src.exists():
        raise SystemExit(f"REFUSED: {src} exists; a run's input is never rewritten")
    conn = sqlite3.connect(t.STORE, uri=True)
    whys = {}
    for run in json.loads((RECHECK / "state.json").read_text(encoding="utf-8")):
        whys.update({k: v["why"] for k, v in json.loads((RECHECK / "out" / f"{run}.json").read_text(
            encoding="utf-8")).items()})
    body = []
    for rid in recheck_ids():
        a = q23.stored_assertion(conn, rid)
        x = {"id": rid, "value": a.value, "quotes": a.citation_context or "", "provenance": a.provenance}
        body.append({**reader_item(x, t.source_file(conn, rid)), "recheck_why": whys[rid]})
    print(f"{Q14_RUN}: {len(body)} items, {sum(1 for x in body if not x['file'])} without a local file")
    if "--write" in args:
        src.write_text(json.dumps({"run": Q14_RUN, "items": body}, indent=1, ensure_ascii=False), encoding="utf-8")
    else:
        print("DRY RUN: nothing written. Re-run with --write.")
    return 0


def anchor_of(provenance: str) -> str:
    return provenance.split(", ", 1)[1] if ", " in provenance else provenance


def decided_one(conn, item: dict, r: dict, texts: dict[str, str]):
    """(assertion, verified, fields) for one decided item: a "quotes too short" item's quotes added; a "value says
    more" item's value cut to its cut_value, with its cut_basis added as quotes. The value as the reader saw it must
    still be the stored one."""
    a = q23.stored_assertion(conn, item["id"])
    cut = (COORDINATOR_CUT.get(item["id"], r.get("cut_value") or "").strip() if r.get("class") == MORE else "")
    if a.value != item["value"] and not (cut and a.value == cut):  # the cut, once written, is what a re-run finds
        raise ValueError(f"{item['id']}: its value changed in the store since the reader saw it")
    if not item["file"]:
        raise ValueError(f"{item['id']}: no local copy to check the quotes against")
    text = texts.setdefault(item["file"], source_text(item["file"]))
    if r.get("class") == SHORT:
        a.citation_context = q23.with_added(a.citation_context, q23_cited(r["source_quotes"], r["anchor"]))
        fields = {"citation_context"}
    elif r.get("class") == MORE and str(r.get("cut_value") or "").strip() and r.get("cut_basis"):
        a.value = COORDINATOR_CUT.get(item["id"], r["cut_value"]).strip()
        if item["id"] in CUT_QUOTES_ONLY:
            a.citation_context = "; ".join(q23_cited(cut_basis(item["id"], r["cut_basis"]),
                                                     CUT_QUOTES_ONLY[item["id"]]))
        else:
            a.citation_context = q23.with_added(a.citation_context, q23_cited(cut_basis(item["id"], r["cut_basis"]),
                                                                              anchor_of(a.provenance)))
        fields = {"value", "citation_context"}
    else:
        raise ValueError(f"{item['id']}: decided, but its result is neither requoted nor cut: {r.get('class')!r}")
    return a, require_verbatim(a.id, a.citation_context, text, value=a.value), fields


def decided_results() -> dict[str, tuple[dict, dict]]:
    """id -> (the item as its reader saw it, the reader's result), for every id q7, q8 and q14 decided."""
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    out = {}
    for run in state["runs"]:
        if (WORK / "out" / f"{run}.json").exists():
            given, _, result = _run_files(run)
            items = {x["id"]: x for x in given["items"]}
            out.update({k: (items[k], result[k]) for k in (*Q7, *Q8) if k in items and k in result})
    s = WORK / "out" / f"{Q14_RUN}.json"
    if s.exists():
        given = json.loads((WORK / "in" / f"{Q14_RUN}.json").read_text(encoding="utf-8"))["items"]
        result = json.loads(s.read_text(encoding="utf-8"))
        out.update({x["id"]: (x, result[x["id"]]) for x in given if x["id"] in result})
    return out


def decided(args: list[str]) -> int:
    """Write q7, q8 and q14: every check before any write; verified backup first; a second apply writes nothing."""
    apply = "--apply" in args
    want = [*Q7, *Q8, *recheck_ids()]
    got = decided_results()
    missing = [k for k in want if k not in got]
    if missing:
        raise SystemExit(f"REFUSED: no reader's result for {missing}")
    # An item s001's reader found already held is not written; it is named, for the team lead (F146's audit prompt
    # called it "held in part", the reader with the paper open found its quotes hold it).
    held = [k for k in want if got[k][1].get("class") == HOLD and k not in (*Q7, *Q8)]
    if held:
        print(f"{len(held)} read again and found held by their stored quotes, not written: {', '.join(held)}")
    _, DB_PATH, _ = script_paths(__file__)
    texts: dict[str, str] = {}
    with connect(DB_PATH) as conn:
        plan = [decided_one(conn, *got[k], texts) for k in want if k not in held]
    cuts = [a.id for a, _, f in plan if "value" in f]
    print(f"{len(plan)} decided: {len(plan) - len(cuts)} requoted, {len(cuts)} cut ({', '.join(cuts)}); every quote "
          "verbatim in its paper, every figure quoted")
    if not apply:
        print("DRY RUN: nothing written. Re-run with --apply.")
        return 0
    backup_before_write(DB_PATH, "Sprint 20 F157 decided q7 q8 q14")
    written = 0
    with connect(DB_PATH) as conn:
        for a, verified, fields in plan:
            written += bool(sync_decided_assertion(conn, a, verified, DECIDED_NOTE, DECIDED_ON, fields))
    print(f"{written} written, {len(plan) - written} already as wanted")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["recheck"]:
        return recheck(args[1:])
    if args[:1] == ["decided"]:
        return decided(args[1:])
    if args[:1] == ["draw"]:
        return draw(args[1:])
    if args[:1] == ["check"]:
        return check(args[1])
    if args[:1] == ["verify"]:
        return verify(args[1])
    if args[:1] == ["report"]:
        return report()
    if args[:1] == ["apply"]:
        return apply_(args[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
