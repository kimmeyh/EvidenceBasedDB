#!/usr/bin/env python3
r"""Sprint 21 Task C (F167): how often F146's audit calls a part-held value "held", and whether a new prompt fixes it.

F157's readers, with each paper open, found 12 of 38 "held" controls not held (Sprint 20, q8). This script measures
the rate on a fixed sample and compares the audit prompt as it ran in Sprint 18 with a new one, on the same items, the
same day, with the same controls (INTAKE_WORKFLOW.md section 90). Every item was called "held" by the Sprint 18 audit,
so a second audit would call fewer of them "held" by chance alone: "before" is the old prompt run again here, never the
Sprint 18 verdicts.

Three passes over the same SIZE items, each in runs of PER_RUN with 3 hidden controls whose answers are known:

- **truth** (`t001`...): a Sonnet 5.5 reader opens each item's paper and classes it as F157 does ("quotes hold it",
  "quotes too short", "value says more than the source", "cannot tell"). The question is the audit's own: do the
  stored quotes hold every part of the value? The paper is open to read the quotes in context and to tell a short
  quote from a value that says more. Controls: an item shown with another paper's value ("value says more than the
  source"); a Sprint 20 batch 1 item shown with the quotes it had before its requote ("quotes too short"); a batch 1
  item with its requoted quotes, which the Sprint 20 re-check called "held" ("quotes hold it").
- **old** and **new** (`a001`...; one input, two outputs): the audit's question with no paper, under
  `manifests/sprint18_f146/AUDIT_PROMPT.md` (as it ran) and `manifests/sprint21_f167/AUDIT_PROMPT.md`. Controls: an
  item under another paper's value ("not held"), a batch 1 item with its old quotes ("held in part"), a batch 1 item
  with its requoted quotes ("held").

Left out of the draw: the 2 computed values, every item F153 or F157 drew or used as a control, and any item the
store has changed since the audit. Nothing here writes the store.

    python scripts/sprint21_f167_audit.py draw [--write]
    python scripts/sprint21_f167_audit.py verify <tNNN>        (the truth reader's own check, the same for every item)
    python scripts/sprint21_f167_audit.py check <tNNN | old aNNN | new aNNN>   (the coordinator's, controls included)
    python scripts/sprint21_f167_audit.py report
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

from store import resolvers  # noqa: E402

import f146_checks as f146  # noqa: E402
import f153_triage as t  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


s20 = _load("s20_requotes", "sprint20_f157_requotes.py")

WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f167")
SEED = "F167-sprint21-2026-12-12"
SIZE = 100
PER_RUN = 25
HOLD, SHORT, MORE, CANNOT = t.SOURCE_CLASSES
PROMPTS = {"old": ROOT / "manifests" / "sprint18_f146" / "AUDIT_PROMPT.md",
           "new": ROOT / "manifests" / "sprint21_f167" / "AUDIT_PROMPT.md"}


# ------------------------------------------------------------------ the pool

def held_by_run(f146_work: Path = t.F146) -> dict[str, list[dict]]:
    """audit run -> the items its result called "held" (input item as given), controls left out."""
    state = json.loads((f146_work / "state.json").read_text(encoding="utf-8"))
    out = {}
    for f in sorted((f146_work / "audit" / "out").glob("a*.json")):
        controls = state["runs"].get(f.stem, {}).get("controls", {})
        given = {x["id"]: x for x in json.loads((f146_work / "audit" / "in" / f"{f.stem}.json").read_text(
            encoding="utf-8"))["items"]}
        out[f.stem] = [given[k] for k, v in sorted(json.loads(f.read_text(encoding="utf-8")).items())
                       if isinstance(v, dict) and v.get("verdict") == "held" and k not in controls and k in given]
    return out


def used_before(f157: Path = s20.WORK) -> set[str]:
    """Every id F153 or F157 batch 1 drew or used as a control."""
    state = json.loads((f157 / "state.json").read_text(encoding="utf-8"))
    return s20.f153_ids() | {k for r in state["runs"].values() for k in [*r["items"], *r["controls"]]}


def batch1_requoted(f157: Path = s20.WORK) -> dict[str, dict]:
    """Batch 1 items a reader classed "quotes too short" and the Sprint 20 re-check then called "held": id -> the item
    as batch 1 showed it (its quotes before the requote)."""
    state = json.loads((f157 / "state.json").read_text(encoding="utf-8"))
    held_after = set()
    rc = f157 / "recheck"
    for run in json.loads((rc / "state.json").read_text(encoding="utf-8")):
        held_after |= {k for k, v in json.loads((rc / "out" / f"{run}.json").read_text(encoding="utf-8")).items()
                       if isinstance(v, dict) and v.get("verdict") == "held"}
    out = {}
    for run, info in state["runs"].items():
        given = {x["id"]: x for x in json.loads((f157 / "in" / f"{run}.json").read_text(encoding="utf-8"))["items"]}
        res = json.loads((f157 / "out" / f"{run}.json").read_text(encoding="utf-8"))
        for k in info["items"]:
            if k in held_after and isinstance(res.get(k), dict) and res[k].get("class") == SHORT:
                out[k] = given[k]
    return out


def pool(conn) -> tuple[dict[str, list[dict]], Counter]:
    skip = used_before()
    left, out = Counter(), {}
    for run, items in held_by_run().items():
        keep = []
        for x in items:
            why = ("used by F153 or F157" if x["id"] in skip else "computed" if x["id"] in resolvers.COMPUTED
                   else None if s20.unchanged(conn, x) else "changed since the audit")
            if why:
                left[why] += 1
            else:
                keep.append(x)
        if keep:
            out[run] = keep
    return out, left


# ------------------------------------------------------------------ the draw

def stored(conn, rid: str) -> dict:
    v, p, q = conn.execute("SELECT r.value, r.provenance, COALESCE(f.citation_context, '') FROM records r "
                           "JOIN assertion_fields f ON f.record_id = r.id WHERE r.id = ?", (rid,)).fetchone()
    return {"id": rid, "value": v, "quotes": q, "provenance": p}


def controls(p: dict[str, list[dict]], b1: dict[str, dict], chosen: set[str], run: str, conn) -> list[tuple]:
    """Three hidden controls for run number `run`: (item, truth answer, audit answer). Ids are real ids, so a control
    looks like any item; the swapped-value control takes the value's id with a short suffix, as F146's controls do."""
    rest = sorted((x for v in p.values() for x in v if x["id"] not in chosen), key=lambda x: t.sha(SEED, run, x["id"]))
    a = rest[0]
    b = next(x for x in rest[1:] if x["provenance"].split(",")[0] != a["provenance"].split(",")[0])
    swapped = {"id": f"{b['id']}-{int(t.sha(SEED, run), 16) % 97 + 2}", "value": b["value"], "quotes": a["quotes"],
               "provenance": a["provenance"], "file_of": a["id"]}
    ids = sorted((k for k in b1 if k not in chosen), key=lambda k: t.sha(SEED, run, "b1", k))
    old_quotes = {k: b1[ids[0]][k] for k in ("id", "value", "quotes", "provenance")}
    requoted = stored(conn, ids[1])
    return [(swapped, MORE, "not held"), (old_quotes, SHORT, "held in part"), (requoted, HOLD, "held")]


def draw(args: list[str]) -> int:
    state_path = WORK / "state.json"
    if state_path.exists():
        raise SystemExit(f"REFUSED: {state_path} exists; inputs are never rewritten")
    conn = sqlite3.connect(t.STORE, uri=True)
    p, left = pool(conn)
    picked = t.sample(p, SIZE, SEED)
    b1 = batch1_requoted()
    chosen = {x["id"] for x in picked}
    print(f"pool {sum(len(v) for v in p.values())} \"held\" items after leaving out {dict(left)}; drawn {len(picked)};"
          f" batch 1 items for controls {len(b1)}")
    state = {"seed": SEED, "runs": {}}
    for i in range(0, len(picked), PER_RUN):
        n = i // PER_RUN + 1
        ctl = controls(p, b1, chosen | {c for r in state["runs"].values() for c in r["controls"]}, str(n), conn)
        items = [{k: x[k] for k in ("id", "value", "quotes", "provenance")} for x in picked[i:i + PER_RUN]]
        body = items + [{k: c[k] for k in ("id", "value", "quotes", "provenance")} for c, _, _ in ctl]
        files = {x["id"]: t.source_file(conn, x["id"]) for x in items}
        files.update({c["id"]: t.source_file(conn, c.get("file_of", c["id"])) for c, _, _ in ctl})
        truth = sorted(({**x, "file": files[x["id"]]} for x in body), key=lambda x: t.sha(f"t{n:03d}", x["id"]))
        audit = sorted(body, key=lambda x: t.sha(f"a{n:03d}", x["id"]))
        state["runs"][f"{n:03d}"] = {"items": [x["id"] for x in items],
                                     "controls": {c["id"]: {"truth": want_t, "audit": want_a} for c, want_t, want_a in ctl}}
        print(f"t{n:03d} / a{n:03d}: {len(body)} items, {len(ctl)} hidden controls, "
              f"{sum(1 for x in truth if not x['file'])} without a local file")
        if "--write" in args:
            for part, name, rows in (("truth", f"t{n:03d}", truth), ("audit", f"a{n:03d}", audit)):
                src = WORK / part / "in" / f"{name}.json"
                src.parent.mkdir(parents=True, exist_ok=True)
                src.write_text(json.dumps({"run": name, "items": rows}, indent=1, ensure_ascii=False), encoding="utf-8")
    if "--write" in args:
        state_path.write_text(json.dumps(state, indent=1), encoding="utf-8")
    else:
        print("DRY RUN: nothing written. Re-run with --write.")
    return 0


# ------------------------------------------------------------------ the checks

def _state() -> dict:
    return json.loads((WORK / "state.json").read_text(encoding="utf-8"))


def out_path(part: str, run: str) -> Path:
    return WORK / ("truth" if part == "truth" else "audit") / ("out" if part == "truth" else f"out_{part}") / f"{run}.json"


def verify(run: str) -> int:
    """The truth reader's check: the same for every item (never names a control)."""
    given = json.loads((WORK / "truth" / "in" / f"{run}.json").read_text(encoding="utf-8"))
    result = json.loads(out_path("truth", run).read_text(encoding="utf-8"))
    bad = s20.reader_problems(given, result, {})
    print("\n".join(bad + [f"{run}: {len(bad)} problems"]))
    return 1 if bad else 0


def problems(part: str, run: str) -> list[str]:
    n = run[1:]
    ctl = _state()["runs"][n]["controls"]
    if part == "truth":
        given = json.loads((WORK / "truth" / "in" / f"{run}.json").read_text(encoding="utf-8"))
        result = json.loads(out_path("truth", run).read_text(encoding="utf-8"))
        return s20.reader_problems(given, result, {}) + [
            f"control {k}: answered {result.get(k, {}).get('class')!r}, known {v['truth']!r}"
            for k, v in sorted(ctl.items()) if result.get(k, {}).get("class") != v["truth"]]
    given = json.loads((WORK / "audit" / "in" / f"{run}.json").read_text(encoding="utf-8"))["items"]
    result = json.loads(out_path(part, run).read_text(encoding="utf-8"))
    bad, answered = f146.problems("audit", given, result, {k: v["audit"] for k, v in ctl.items()})
    if part == "new":
        bad += parts_problems(given, result)
    return bad + [f"{k}: left out" for k in sorted({x["id"] for x in given} - answered)]


def parts_problems(given: list[dict], result: dict) -> list[str]:
    """The new prompt's rule: a "held" verdict lists the value's parts, each with words copied from its own quotes."""
    quotes = {x["id"]: x["quotes"] for x in given}
    out = []
    for k, r in sorted(result.items()):
        if k not in quotes or not isinstance(r, dict) or r.get("verdict") != "held":
            continue
        ps = r.get("parts")
        if not isinstance(ps, list) or not ps:
            out.append(f"{k}: a held verdict lists its parts")
            continue
        for p in ps:
            if not (isinstance(p, dict) and str(p.get("part") or "").strip() and str(p.get("quote") or "").strip()):
                out.append(f"{k}: each part has a part and a quote")
            elif p["quote"].strip() not in quotes[k]:
                out.append(f"{k}: part {p['part'][:40]!r}: quote not in the item's quotes: {p['quote'][:60]!r}")
    return out


def check(args: list[str]) -> int:
    part, run = (("truth", args[0]) if args[0].startswith("t") else (args[0], args[1]))
    bad = problems(part, run)
    print("\n".join(bad + [f"{part} {run}: {len(bad)} problems"]))
    return 1 if bad else 0


# ------------------------------------------------------------------ the report

def wrong_held(truth: dict[str, str], verdict: dict[str, str]) -> tuple[int, int]:
    """Of the items an audit called "held" and the truth pass could decide, how many the paper shows are not held."""
    decided = [k for k, v in verdict.items() if v == "held" and truth.get(k) in (HOLD, SHORT, MORE)]
    return sum(1 for k in decided if truth[k] != HOLD), len(decided)


def results(part: str) -> dict[str, str]:
    out = {}
    for n, info in _state()["runs"].items():
        f = out_path(part, ("t" if part == "truth" else "a") + n)
        if f.exists():
            r = json.loads(f.read_text(encoding="utf-8"))
            key = "class" if part == "truth" else "verdict"
            out.update({k: r[k][key] for k in info["items"] if isinstance(r.get(k), dict)})
    return out


def report() -> int:
    truth = results("truth")
    held_total = sum(len(v) for v in held_by_run().values())
    print(f"truth: {dict(Counter(truth.values()))} of {len(truth)}")
    k = sum(1 for v in truth.values() if v in (SHORT, MORE))
    n = sum(1 for v in truth.values() if v in (HOLD, SHORT, MORE))
    if n:
        lo, hi = t.wilson(k, n)
        print(f"Sprint 18 audit's wrong \"held\": {k}/{n} (95% interval {lo:.0%} to {hi:.0%}); of its {held_total:,} "
              f"\"held\" items, about {round(held_total * lo):,} to {round(held_total * hi):,} in doubt")
    for part in ("old", "new"):
        v = results(part)
        if v:
            w, m = wrong_held(truth, v)
            lo, hi = t.wilson(w, m) if m else (0.0, 0.0)
            print(f"{part} prompt: {dict(Counter(v.values()))}; wrong \"held\" {w}/{m} (95% interval {lo:.0%} to "
                  f"{hi:.0%})")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(__doc__)
        return 2
    cmd, rest = args[0], args[1:]
    if cmd == "draw":
        return draw(rest)
    if cmd == "verify":
        return verify(rest[0])
    if cmd == "check":
        return check(rest)
    if cmd == "report":
        return report()
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
