#!/usr/bin/env python3
"""F153 (Sprint 19 Task F): a sample triage of 100 "held in part" results from F146's HIGH audit, to measure the real
defect rate before anyone fixes 4,672 items one by one.

"Held in part" (F146, intake section 79): the value says something its quotes do not. The audit's readers varied
from about 50 to about 90 of each 200, so the count is a list to review, not a rate. Each sampled item is classed:

- "real overstatement": the value claims something its quotes do not support (a condition, a method, a number, a
  scope or a strength the quotes lack): HIGH is not earned as the value stands;
- "wording only": the value says what its quotes say, in other words or with context that adds no claim;
- "reader wrong": the quotes hold the value in full; the audit's "held in part" was mistaken.

The sample: SIZE items drawn with a fixed seed (`sha256(SEED, id)` order, so it can be drawn again), spread across
the audit's runs by largest remainder in proportion to each run's "held in part" count, so no one audit reader's
strictness dominates. Two inputs of 50, each with CONTROLS control items whose answer is known (an assertion shown
with another assertion's value, which its quotes cannot hold: "real overstatement"). A result that gets a control
wrong is flagged whole. Read-only on the store: it opens nothing but F146's files; nothing is written to the store.
Results stay outside git (WORK); the rate and its interval go in INTAKE_WORKFLOW.md.

    python scripts/f153_triage.py sample [--write]   # the sample and the two inputs (WORK/in/t001.json, t002.json)
    python scripts/f153_triage.py check <run>        # a result at WORK/out/<run>.json
    python scripts/f153_triage.py report             # the classes, the rate with its 95% interval (Wilson)
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from collections import Counter
from pathlib import Path

F146 = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f146")
WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f153")
SEED = "F153-sprint19-2026-11-25"
SIZE = 100
PER_RUN = 50
CONTROLS = 3
CLASSES = ("real overstatement", "wording only", "reader wrong")


def sha(*parts: str) -> str:
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()


def held_in_part(f146: Path = F146) -> dict[str, list[dict]]:
    """audit run -> its "held in part" items (input item plus the audit's why), controls left out."""
    state = json.loads((f146 / "state.json").read_text(encoding="utf-8"))
    out = {}
    for f in sorted((f146 / "audit" / "out").glob("a*.json")):
        run = f.stem
        result = json.loads(f.read_text(encoding="utf-8"))
        controls = state["runs"].get(run, {}).get("controls", {})
        given = {x["id"]: x for x in json.loads((f146 / "audit" / "in" / f"{run}.json").read_text(
            encoding="utf-8"))["items"]}
        out[run] = [{**given[k], "audit_run": run, "audit_why": v.get("why", "")} for k, v in sorted(result.items())
                    if isinstance(v, dict) and v.get("verdict") == "held in part" and k not in controls and k in given]
    return out


def allocate(counts: dict[str, int], size: int) -> dict[str, int]:
    """Largest remainder: each run's share of `size` in proportion to its count; ties by run name."""
    total = sum(counts.values())
    exact = {r: size * n / total for r, n in counts.items()}
    take = {r: int(x) for r, x in exact.items()}
    for r in sorted(exact, key=lambda r: (-(exact[r] - take[r]), r))[:size - sum(take.values())]:
        take[r] += 1
    return take


def sample(pool: dict[str, list[dict]], size: int = SIZE, seed: str = SEED) -> list[dict]:
    take = allocate({r: len(v) for r, v in pool.items() if v}, size)
    out = []
    for r, n in sorted(take.items()):
        out += sorted(pool[r], key=lambda x: sha(seed, x["id"]))[:n]
    return out


def controls(pool: dict[str, list[dict]], chosen: set[str], run: str, n: int = CONTROLS) -> list[dict]:
    """Items not in the sample, each shown with another item's value (from a different paper): its quotes cannot
    hold it."""
    rest = sorted((x for v in pool.values() for x in v if x["id"] not in chosen), key=lambda x: sha(SEED, run, x["id"]))
    out = []
    for a, b in zip(rest[0::2], rest[1::2]):
        if len(out) == n:
            break
        if a["provenance"].split(",")[0] != b["provenance"].split(",")[0]:
            out.append({**a, "id": f"control-{run}-{len(out) + 1}", "value": b["value"],
                        "audit_why": "the value says more than the quotes hold"})
    return out


def write(args: list[str]) -> int:
    pool = held_in_part()
    picked = sample(pool)
    print(f"{sum(len(v) for v in pool.values())} held in part in {len(pool)} runs; sample {len(picked)} from "
          f"{len({x['audit_run'] for x in picked})} runs")
    if "--write" not in args:
        return 0
    chosen = {x["id"] for x in picked}
    for i in range(0, len(picked), PER_RUN):
        run = f"t{i // PER_RUN + 1:03d}"
        src = WORK / "in" / f"{run}.json"
        if src.exists():
            raise SystemExit(f"REFUSED: {src} exists; a run's input is never rewritten")
        ctl = controls(pool, chosen, run)
        body = sorted(picked[i:i + PER_RUN] + ctl, key=lambda x: sha(run, x["id"]))
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(json.dumps({"run": run, "seed": SEED, "items": body,
                                   "controls": {c["id"]: "real overstatement" for c in ctl}},
                                  indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"wrote {src} ({len(body)} items, {len(ctl)} controls)")
    return 0


def problems(given: dict, result) -> list[str]:
    if not isinstance(result, dict):
        return ["the result is not a JSON object keyed by item id"]
    ids = {x["id"] for x in given["items"]}
    out = [f"{k}: not an item of this run" for k in sorted(set(result) - ids)]
    out += [f"{k}: left out" for k in sorted(ids - set(result))]
    for k in sorted(set(result) & ids):
        r = result[k]
        if not isinstance(r, dict) or r.get("class") not in CLASSES:
            out.append(f"{k}: class must be one of {CLASSES}")
            continue
        if not str(r.get("why") or "").strip():
            out.append(f"{k}: no why")
        if k in given["controls"] and r["class"] != given["controls"][k]:
            out.append(f"{k}: a control whose answer is {given['controls'][k]!r} was answered {r['class']!r}")
    return out


def check(run: str) -> int:
    given = json.loads((WORK / "in" / f"{run}.json").read_text(encoding="utf-8"))
    result = json.loads((WORK / "out" / f"{run}.json").read_text(encoding="utf-8"))
    bad = problems(given, result)
    print("\n".join(bad + [f"{run}: {len(bad)} problems"]))
    return 1 if bad else 0


# ------------------------------------------------- pass 2: the sample against its source

SOURCE_CLASSES = ("quotes hold it", "quotes too short", "value says more than the source", "cannot tell")
SOURCE_PER_RUN = 25
STORE = "file:///D:/Data/Harold/EvidenceBasedDB/store/evidence.db?mode=ro"


def source_file(conn, assertion_id: str) -> str:
    """The local copy of the paper an assertion came from (read only), or ''."""
    import reading_list
    row = conn.execute("SELECT f.access FROM paper_yields y JOIN paper_fields f ON f.record_id = y.paper_id "
                       "WHERE y.assertion_id = ?", (assertion_id,)).fetchone()
    return reading_list.local_copy(row[0]) if row and row[0] else ""


def source_controls(pool: dict[str, list[dict]], held: list[dict], chosen: set[str], run: str) -> dict[str, tuple]:
    """Hidden controls with real ids and real whys, answers kept in the state file, never in the input: two items
    the audit found "held" (answer "quotes hold it"), and one sampled-out item shown with another paper's value
    (answer "value says more than the source"). A reader that gives every item one answer fails one kind."""
    hs = sorted((x for x in held if x["id"] not in chosen), key=lambda x: sha(SEED, run, x["id"]))[:2]
    rest = sorted((x for v in pool.values() for x in v if x["id"] not in chosen), key=lambda x: sha(SEED, run, x["id"]))
    a = rest[0]
    b = next(x for x in rest[1:] if x["provenance"].split(",")[0] != a["provenance"].split(",")[0])
    out = {x["id"]: (dict(x, audit_why=rest[i + 2]["audit_why"]), "quotes hold it") for i, x in enumerate(hs)}
    out[a["id"]] = (dict(a, value=b["value"]), "value says more than the source")
    return out


def held_items(f146: Path = F146) -> list[dict]:
    state = json.loads((f146 / "state.json").read_text(encoding="utf-8"))
    out = []
    for f in sorted((f146 / "audit" / "out").glob("a*.json")):
        controls = state["runs"].get(f.stem, {}).get("controls", {})
        given = {x["id"]: x for x in json.loads((f146 / "audit" / "in" / f"{f.stem}.json").read_text(
            encoding="utf-8"))["items"]}
        out += [given[k] for k, v in sorted(json.loads(f.read_text(encoding="utf-8")).items())
                if isinstance(v, dict) and v.get("verdict") == "held" and k not in controls and k in given]
    return out


def write_source(args: list[str]) -> int:
    import sqlite3
    pool = held_in_part()
    picked = sample(pool)
    chosen = {x["id"] for x in picked}
    held = held_items()
    conn = sqlite3.connect(STORE, uri=True)
    state_path = WORK / "source_state.json"
    if state_path.exists():
        raise SystemExit(f"REFUSED: {state_path} exists; pass 2 inputs are never rewritten")
    state = {"seed": SEED, "runs": {}}
    for i in range(0, len(picked), SOURCE_PER_RUN):
        run = f"s{i // SOURCE_PER_RUN + 1:03d}"
        ctl = source_controls(pool, held, chosen | set().union(*[set(r["controls"]) for r in state["runs"].values()]),
                              run)
        body = [dict(x) for x in picked[i:i + SOURCE_PER_RUN]] + [c for c, _ in ctl.values()]
        for x in body:
            x["file"] = source_file(conn, x["id"])
            x.pop("audit_run", None)
        body.sort(key=lambda x: sha(run, x["id"]))
        if "--write" in args:
            src = WORK / "in" / f"{run}.json"
            src.parent.mkdir(parents=True, exist_ok=True)
            src.write_text(json.dumps({"run": run, "items": body}, indent=1, ensure_ascii=False), encoding="utf-8")
        state["runs"][run] = {"items": [x["id"] for x in picked[i:i + SOURCE_PER_RUN]],
                              "controls": {k: want for k, (_, want) in ctl.items()}}
        print(f"{run}: {len(body)} items, {len(ctl)} hidden controls, {sum(1 for x in body if not x['file'])} "
              f"without a local file")
    if "--write" in args:
        state_path.write_text(json.dumps(state, indent=1), encoding="utf-8")
    return 0


def source_problems(given: dict, result, controls: dict[str, str]) -> list[str]:
    if not isinstance(result, dict):
        return ["the result is not a JSON object keyed by item id"]
    ids = {x["id"] for x in given["items"]}
    out = [f"{k}: not an item of this run" for k in sorted(set(result) - ids)]
    out += [f"{k}: left out" for k in sorted(ids - set(result))]
    for k in sorted(set(result) & ids):
        r = result[k]
        if not isinstance(r, dict) or r.get("class") not in SOURCE_CLASSES:
            out.append(f"{k}: class must be one of {SOURCE_CLASSES}")
            continue
        if not str(r.get("why") or "").strip():
            out.append(f"{k}: no why")
        if r["class"] == "quotes too short" and not r.get("source_quote"):
            out.append(f"{k}: 'quotes too short' needs the source_quote that holds the missing words")
        if k in controls and r["class"] != controls[k]:
            out.append(f"control {k}: answered {r['class']!r}")
    return out


def check_source(run: str) -> int:
    given = json.loads((WORK / "in" / f"{run}.json").read_text(encoding="utf-8"))
    controls = json.loads((WORK / "source_state.json").read_text(encoding="utf-8"))["runs"][run]["controls"]
    result = json.loads((WORK / "out" / f"{run}.json").read_text(encoding="utf-8"))
    bad = source_problems(given, result, controls)
    print("\n".join(bad + [f"{run}: {len(bad)} problems"]))
    return 1 if bad else 0


def report_source() -> int:
    state = json.loads((WORK / "source_state.json").read_text(encoding="utf-8"))
    classes = Counter()
    for run, r in state["runs"].items():
        res = WORK / "out" / f"{run}.json"
        if res.exists():
            got = json.loads(res.read_text(encoding="utf-8"))
            classes.update(got[k]["class"] for k in r["items"] if k in got)
    n = sum(classes.values())
    total = sum(len(v) for v in held_in_part().values())
    for c in SOURCE_CLASSES:
        lo, hi = wilson(classes[c], n)
        print(f"{c}: {classes[c]}/{n} (95% interval {lo:.0%} to {hi:.0%}; of the {total:,}, about "
              f"{round(total * lo):,} to {round(total * hi):,})")
    return 0


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def report(args: list[str]) -> int:
    classes = Counter()
    for src in sorted((WORK / "in").glob("t*.json")):
        given = json.loads(src.read_text(encoding="utf-8"))
        res = WORK / "decided" / f"{src.stem}.json"  # the coordinator's checked classes, else the subagent's
        res = res if res.exists() else WORK / "out" / f"{src.stem}.json"
        result = json.loads(res.read_text(encoding="utf-8"))
        classes.update(result[k]["class"] for k in result if k not in given["controls"])
    n = sum(classes.values())
    k = classes["real overstatement"]
    lo, hi = wilson(k, n)
    total = sum(len(v) for v in held_in_part().values())
    print(f"{n} classed: {dict(classes)}; quotes do not hold the full value {k}/{n} = {k / n:.0%} (95% interval "
          f"{lo:.0%} to {hi:.0%}); of the {total:,}, about {round(total * lo):,} to {round(total * hi):,}"
          if n else "nothing classed")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["sample"]:
        return write(args[1:])
    if args[:1] == ["check"]:
        return check(args[1])
    if args[:1] == ["report"]:
        return report(args[1:])
    if args[:1] == ["source"]:
        return write_source(args[1:])
    if args[:1] == ["check-source"]:
        return check_source(args[1])
    if args[:1] == ["report-source"]:
        return report_source()
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
