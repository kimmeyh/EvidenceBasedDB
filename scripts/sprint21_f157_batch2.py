#!/usr/bin/env python3
r"""Sprint 21 Task D (F157, batch 2): requote 470 more of F146's "held in part" HIGH items from their papers
(INTAKE_WORKFLOW.md section 91), then re-check the requoted ones with F167's audit prompt.

Sprint 20's batch 1 (`scripts/sprint20_f157_requotes.py`, section 87) is run again here with three things changed,
and nothing else: its folder (WORK, `work\f157b2`), its seed (SEED) and its date. The Sprint 20 script is loaded
as its own module copy and never edited, so batch 1 still draws, checks and applies exactly what it did.

Left out of the draw, besides what batch 1 left out (F153's 100 and controls, the computed values, any item changed
since the audit): every item and control of batch 1 and its re-read run s001, and every item and control of F167
(section 90), so no item is read twice and no control is one a reader has seen.

- `draw [--write]`, `verify <run>`, `check <run>`, `report`, `apply [--apply]`: batch 1's commands, on WORK.
- `recheck-draw [--write]`: every item `apply` requoted, as it now stands in the store, in runs of 25 for F167's
  audit prompt (`manifests/sprint21_f167/AUDIT_PROMPT.md`), inputs in WORK\recheck\in\cNNN.json.
- `recheck-check <run>`: the result in WORK\recheck\out\cNNN.json, by F167's `check new` rules (each "held" names a
  stored quote for each part of the value).
- `recheck-report`: the totals over every re-check run; refuses while any run is missing or has a problem.
- `decided [--apply]`: q4, q5 and q7 (SPRINT_21_DECISIONS.md) as recommended: the 5 cut values, the 18 agreed
  controls' quotes, and f151's quote fix; verified backup first.
"""
from __future__ import annotations

import importlib.util
import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


s20 = _load("f157_batch2_s20", "sprint20_f157_requotes.py")
f146 = _load("f157_batch2_f146", "f146_checks.py")

WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f157b2")
BATCH1 = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f157")
F167 = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f167")
SEED = "F157-sprint21-batch2-2026-12-12"
TODAY = "2026-12-12"
NOTE = (f"{TODAY} (Sprint 21 Task D, F157 batch 2): quotes added that hold the value, after F146's audit found it "
        "held in part (INTAKE_WORKFLOW.md section 91); scripts/sprint21_f157_batch2.py")
PER_RUN = 25


def state_ids(state_file: Path) -> set[str]:
    """Every item and control id of a batch's state file (runs -> items and controls)."""
    if not state_file.exists():
        return set()
    runs = json.loads(state_file.read_text(encoding="utf-8"))["runs"]
    return {k for r in runs.values() for k in [*r["items"], *r["controls"]]}


def run_input_ids(folder: Path) -> set[str]:
    """Every item id in a folder of run inputs ({"items": [{"id": ...}]})."""
    return {x["id"] for f in sorted(folder.glob("*.json"))
            for x in json.loads(f.read_text(encoding="utf-8"))["items"]} if folder.exists() else set()


_F153_IDS = s20.f153_ids  # batch 1's own, kept before the module global is replaced below


def skip_ids() -> set[str]:
    return (_F153_IDS() | state_ids(BATCH1 / "state.json") | run_input_ids(BATCH1 / "in")
            | state_ids(F167 / "state.json"))


# Batch 1's functions read these module globals; set on this module's own copy only.
s20.WORK, s20.SEED, s20.TODAY, s20.NOTE = WORK, SEED, TODAY, NOTE
s20.f153_ids = lambda *a: skip_ids()

# A "held" control is an item F146's audit called "held"; F167 (section 90) found about a third of those are not.
# Where a reader answered such a control "quotes too short" and the coordinator, reading the value, its quotes and
# the reader's new quote, agreed, the control's key is the reader's class here. It is never applied by this script
# (controls are not batch items): each goes to the team lead, as Sprint 20's q8 did. id -> (class, the coordinator's
# reason), 2026-12-12.
AGREED_CONTROLS = {
    "cha-section33-simulation-strategy": (s20.SHORT, "the stored quote says the input is λ and never says λ is the "
                                                     "generalized Bloch vector the value names"),
    "framework-contribution-scope": (s20.SHORT, "the stored fragments stop before 'the creation of QCNN search "
                                                "spaces' and before 'complexity'"),
    "ippdt-theorem-4-16-gap-fidelity":(s20.SHORT, "the stored quotes give the hypothesis, two proof fragments and "
                                                   "the certificate, but not the two-sided bound, Eq. (64), itself"),
    "lemma4-orthogonal-state-opposite-expectation": (s20.SHORT, "the stored quotes begin mid-statement and leave "
                                                                "out the X, Y and Z computation the value names"),
    "microheaters-and-tm-mode-design": (s20.SHORT, "the stored quotes leave out the reason for TM modes (the "
                                                   "highest thermo-optic coefficient) and stop before 'flow'"),
    "pulsed-sim-setup": (s20.SHORT, "no stored quote says the results come from numerical simulation"),
    "babu-split-and-platform": (s20.SHORT, "the stored quote stops at 'the IBM', before 'computing platform'"),
    "experiment-simplified-ansatz-p1": (s20.SHORT, "the stored quote never says the difference is from the "
                                                   "numerical simulations"),
    "f151-hgb-default-l2-zero-unstable-at-extreme-imbalance": (s20.SHORT, "no stored quote names the estimator "
                                                                          "class, the deduplicated ULB data or "
                                                                          "the AUPRC metric"),
    "facial-key-lemma": (s20.SHORT, "no stored quote states the bridge-arc setting or the sentence that names "
                                    "the walk"),
    "gbqhd-experiment-setup": (s20.SHORT, "no stored quote says the 1000 runs are of the classical methods from "
                                          "uniform random starts, or that the quantum ones use numerical integration"),
    "li2024-device-g-and-q": (s20.SHORT, "no stored quote names g as the photon-photon coupling coefficient"),
    "qhd-cd-heavy-edge-coarsening":(s20.SHORT, "no stored quote says 'at each coarsening step' or gives the edge "
                                                "weight formula"),
    "qrnn-qubit-count-formula": (s20.SHORT, "the stored quote stops at 'and ord', before ord is defined"),
    "qtc-pipeline-setup":(s20.SHORT, "no stored quote says the 20 features are TF-IDF features"),
    "qtransformer-survey-two-paradigms": (s20.SHORT, "the stored quote never says the studies are of quantum "
                                                     "Transformers"),
    "rbf-baseline-setup": (s20.SHORT, "no stored quote says the RBF kernel is the classical baseline"),
    "reshqcnn-synthetic-data": (s20.SHORT, "no stored quote ties 'idealized conditions' to noise, so 'noise-free' "
                                           "is not held"),
}
_RUN_FILES = s20._run_files


def _run_files_agreed(run: str):
    given, controls, result = _RUN_FILES(run)
    return given, {k: AGREED_CONTROLS.get(k, (v,))[0] for k, v in controls.items()}, result


s20._run_files = _run_files_agreed


def requoted_ids() -> list[str]:
    """Every item `apply` requotes: a checked run's "quotes too short" items."""
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    out = []
    for run in s20.checked_runs():
        result = json.loads((WORK / "out" / f"{run}.json").read_text(encoding="utf-8"))
        out += [k for k in state["runs"][run]["items"] if result[k]["class"] == s20.SHORT]
    return out


def recheck_draw(args: list[str]) -> int:
    folder = WORK / "recheck" / "in"
    if folder.exists() and any(folder.iterdir()):
        raise SystemExit(f"REFUSED: {folder} holds inputs; a run's input is never rewritten")
    conn = sqlite3.connect(s20.t.STORE, uri=True)
    ids = requoted_ids()
    body = []
    for rid in ids:
        a = s20.q23.stored_assertion(conn, rid)
        if a.value is None:
            raise SystemExit(f"REFUSED: {rid} is not in the store")
        body.append({"id": rid, "value": a.value, "quotes": a.citation_context or "", "provenance": a.provenance})
    runs = {f"c{i // PER_RUN + 1:03d}": body[i:i + PER_RUN] for i in range(0, len(body), PER_RUN)}
    print(f"{len(body)} requoted items in {len(runs)} runs")
    if "--write" in args:
        folder.mkdir(parents=True, exist_ok=True)
        for run, items in runs.items():
            (folder / f"{run}.json").write_text(json.dumps({"run": run, "items": items}, indent=1,
                                                           ensure_ascii=False), encoding="utf-8")
    else:
        print("DRY RUN: nothing written. Re-run with --write.")
    return 0


def recheck_problems(given: list[dict], result) -> list[str]:
    f167 = _load("f157_batch2_f167", "sprint21_f167_audit.py")
    bad, answered = f146.problems("audit", given, result, {})
    if isinstance(result, dict):
        bad += f167.parts_problems(given, result)
    return bad + [f"{k}: left out" for k in sorted({x["id"] for x in given} - answered)]


def recheck_check(run: str) -> int:
    given = json.loads((WORK / "recheck" / "in" / f"{run}.json").read_text(encoding="utf-8"))["items"]
    result = json.loads((WORK / "recheck" / "out" / f"{run}.json").read_text(encoding="utf-8"))
    bad = recheck_problems(given, result)
    verdicts = Counter(r.get("verdict") for r in result.values() if isinstance(r, dict))
    print("\n".join(bad + [f"{run}: {dict(verdicts)}; {len(bad)} problems"]))
    return 1 if bad else 0


# Applied as recommended (docs/sprints/SPRINT_21_DECISIONS.md, the team lead's standing "do as recommended", each
# reported in full so one letter reverses it): q4 = a, the 5 values that say more than their papers take their cut
# values; q5 = a, the 18 agreed controls take their readers' quotes; q7 = a, f151's stored quote that is not verbatim
# in its source (the source bolds its first words) is replaced by two verbatim pieces.
DECIDED_ON = "2026-12-13"
Q4 = ("certrand-lemmas-5-5-to-5-7", "def-quantum-volume", "qci-photons-page-is-overview", "shao-sample-complexity",
      "shmueli-gap-loss-gaussian")
QUOTE_FIX = {"f151-hgb-default-l2-zero-unstable-at-extreme-imbalance": (
    '"Leading alternative not ruled out: a larger `min_samples_leaf`" (Mechanism, markdown bold dropped)',
    '"Leading alternative not ruled out" (Mechanism); "a larger `min_samples_leaf`, which also limits small leaves" '
    '(Mechanism)')}
DECIDED_NOTE = (f"{DECIDED_ON} (Sprint 21 Task D, F157 batch 2, q4, q5 and q7 as recommended): the value cut to what "
                "the paper holds where it said more, or quotes added that hold the value (INTAKE_WORKFLOW.md section "
                "91); scripts/sprint21_f157_batch2.py")


def fixed_quotes(aid: str, context: str) -> str:
    """The stored quotes with QUOTE_FIX applied; refuses when the quote to replace is not there (and not already
    replaced), so a fix never lands on a context it was not written for."""
    if aid not in QUOTE_FIX:
        return context
    old, new = QUOTE_FIX[aid]
    if old in context:
        return context.replace(old, new)
    if new in context:
        return context
    raise ValueError(f"{aid}: the quote QUOTE_FIX replaces is not in the stored quotes")


def decided_one(conn, item: dict, r: dict, texts: dict[str, str]):
    if item["id"] not in QUOTE_FIX:
        return s20.decided_one(conn, item, r, texts)
    a = s20.q23.stored_assertion(conn, item["id"])
    if a.value != item["value"]:
        raise ValueError(f"{item['id']}: its value changed in the store since the reader saw it")
    text = texts.setdefault(item["file"], s20.source_text(item["file"]))
    a.citation_context = s20.q23.with_added(fixed_quotes(a.id, a.citation_context),
                                            s20.q23_cited(r["source_quotes"], r["anchor"]))
    return a, s20.require_verbatim(a.id, a.citation_context, text, value=a.value), {"citation_context"}


def decided(args: list[str]) -> int:
    """Write q4, q5 and q7: every check before any write; verified backup first; a second apply writes nothing."""
    want = [*Q4, *AGREED_CONTROLS]
    state = json.loads((WORK / "state.json").read_text(encoding="utf-8"))
    got = {}
    for run in state["runs"]:
        if (WORK / "out" / f"{run}.json").exists():
            given, _, result = s20._run_files(run)
            items = {x["id"]: x for x in given["items"]}
            got.update({k: (items[k], result[k]) for k in want if k in items and k in result})
    missing = [k for k in want if k not in got]
    if missing:
        raise SystemExit(f"REFUSED: no reader's result for {missing}")
    _, db_path, _ = s20.script_paths(s20.__file__)
    texts: dict[str, str] = {}
    with s20.connect(db_path) as conn:
        plan = [decided_one(conn, *got[k], texts) for k in want]
    cuts = [a.id for a, _, f in plan if "value" in f]
    print(f"{len(plan)} decided: {len(plan) - len(cuts)} requoted, {len(cuts)} cut; every quote verbatim in its paper")
    if "--apply" not in args:
        print("DRY RUN: nothing written. Re-run with --apply.")
        return 0
    s20.backup_before_write(db_path, "Sprint 21 F157 batch 2 decided q4 q5 q7")
    written = 0
    with s20.connect(db_path) as conn:
        for a, verified, fields in plan:
            written += bool(s20.sync_decided_assertion(conn, a, verified, DECIDED_NOTE, DECIDED_ON, fields))
    print(f"{written} written, {len(plan) - written} already as wanted")
    return 0


def recheck_report() -> int:
    """The re-check's totals over every run, with a 95% Wilson interval on the share now held. Refuses while a run
    has no result or a result with a problem, so a total never counts an unchecked run."""
    runs = sorted(p.stem for p in (WORK / "recheck" / "in").glob("c*.json"))
    total, failed = Counter(), []
    for run in runs:
        given = json.loads((WORK / "recheck" / "in" / f"{run}.json").read_text(encoding="utf-8"))["items"]
        out = WORK / "recheck" / "out" / f"{run}.json"
        if not out.exists():
            failed.append(f"{run}: no result")
            continue
        result = json.loads(out.read_text(encoding="utf-8"))
        if recheck_problems(given, result):
            failed.append(f"{run}: has problems")
            continue
        total.update(result[x["id"]]["verdict"] for x in given)
    if failed:
        raise SystemExit("REFUSED: " + "; ".join(failed))
    n, held = sum(total.values()), total["held"]
    lo, hi = _wilson(held, n)
    print(f"{len(runs)} runs, {n} requoted items: {dict(sorted(total.items()))}")
    print(f"held now: {held}/{n} = {held / n:.1%} (95% interval {lo:.1%} to {hi:.1%})")
    return 0


def _wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    p, d = k / n, 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / d
    return max(0.0, c - h), min(1.0, c + h)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["recheck-draw"]:
        return recheck_draw(args[1:])
    if args[:1] == ["recheck-report"]:
        return recheck_report()
    if args[:1] == ["decided"]:
        return decided(args[1:])
    if args[:1] == ["recheck-check"]:
        return recheck_check(args[1])
    if args[:1] in (["draw"], ["check"], ["verify"], ["report"], ["apply"]):
        return s20.main(args)
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
