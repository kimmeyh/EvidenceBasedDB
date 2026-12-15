#!/usr/bin/env python3
r"""Sprint 21 Task E (F165, q3 = MiniLM): rerank each assertion's nearest 20 with a cross-encoder (INTAKE_WORKFLOW.md
section 92).

F154 (Sprint 20, section 88) embedded every assertion and listed each one's nearest assertions from other papers. Its
limit was cost: the nearest neighbor alone gave 39,349 pairs to judge, and the 24 known relations sat at cosines of
0.56 to 0.76 among a million pairs. Here a cross-encoder (`Xenova/ms-marco-MiniLM-L-6-v2`, fastembed, local, on the
CPU, no API spend) reads each listed pair as a pair and scores it, so a threshold on its score can cut the pairs a map
would judge. Read-only on the store; it writes only under WORK, outside git.

Run with the F154 venv's Python, which has fastembed and numpy:

    D:\Data\Harold\EvidenceBasedDB\work\f154\venv\Scripts\python.exe scripts\sprint21_f165_rerank.py near
    ...python.exe scripts\sprint21_f165_rerank.py score          (about 2 hours of CPU; heartbeat in WORK)
    ...python.exe scripts\sprint21_f165_rerank.py recall
    ...python.exe scripts\sprint21_f165_rerank.py sample N --min T [--write]
    ...python.exe scripts\sprint21_f165_rerank.py check RUN
    ...python.exe scripts\sprint21_f165_rerank.py forecast --min T

- `near`: each assertion's nearest K (20) from papers it does not share, from F154's vectors (which must be current:
  run `scripts\sprint20_f154_screen.py embed` first), as distinct pairs, stored with their fingerprint.
- `score`: the cross-encoder's score for each distinct pair, in chunks, kept after each chunk (a stop loses at most one
  chunk), with a heartbeat file; stored with the resolver, the source fingerprint and the date (ADR-0004 A11).
- `recall`: the store's judged relations between two papers (`f146_checks.known_pairs`), found at each assertion's
  reranked top 1, 2, 3 and 5 and at score thresholds, each with a 95% Wilson interval, and the pairs each costs.
- `sample`: N pairs at a score of T or more, by a fixed rule, in map runs of up to 100 with F146's controls, for
  Sprint 18's map prompt; `check` checks a run's result by F146's map rules.
- `forecast`: what a map at T would cost (pairs, runs, subagent hours at Sprint 18's measured rate).
"""
from __future__ import annotations

import hashlib
import json
import math
import sqlite3
import sys
import time
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import f146_checks  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f165")
F154 = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f154")
STORE = "file:///D:/Data/Harold/EvidenceBasedDB/store/evidence.db?mode=ro"
MODEL = "Xenova/ms-marco-MiniLM-L-6-v2"
K = 20
TOPS = (1, 2, 3, 5, 10, 20)
SEED = "F165-sprint21-2026-12-13"
CHUNK = 20_000
RUN_SIZE = 100
PAIRS_PER_HOUR = 600  # Sprint 18's map: about 490 pairs judged in about 50 subagent minutes (section 79)


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """The 95% Wilson score interval for k of n."""
    if n == 0:
        return 0.0, 1.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def pct(k: int, n: int) -> str:
    lo, hi = wilson(k, n)
    return f"{k}/{n} (95% interval {lo:.0%} to {hi:.0%})"


def load():
    conn = sqlite3.connect(STORE, uri=True)
    A = f146_checks.assertions(conn)
    return conn, A


def _f154():
    import importlib.util
    spec = importlib.util.spec_from_file_location("f154_screen", ROOT / "scripts" / "sprint20_f154_screen.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def pair_key(a: str, b: str) -> str:
    return "|".join(sorted((a, b)))


def ranked(near: dict[str, list[str]], scores: dict[str, float]) -> dict[str, list[tuple[str, float]]]:
    """Each assertion's listed neighbors, ordered by the cross-encoder's score, highest first (ties by id)."""
    return {a: sorted(((b, scores[pair_key(a, b)]) for b in lst), key=lambda x: (-x[1], x[0]))
            for a, lst in near.items()}


def rerank_ranks(known: set, order: dict[str, list[tuple[str, float]]]) -> dict[tuple, int | None]:
    """Each known pair's best reranked position from either side, or None when neither lists the other."""
    out = {}
    for a, b in known:
        rs = [[n for n, _ in order.get(x, [])].index(y) + 1 for x, y in ((a, b), (b, a))
              if y in [n for n, _ in order.get(x, [])]]
        out[(a, b)] = min(rs) if rs else None
    return out


def pairs_at_top(order: dict, t: int) -> int:
    return len({pair_key(a, b) for a, lst in order.items() for b, _ in lst[:t]})


# ---------------------------------------------------------------- near

def near(args: list[str]) -> int:
    f154 = _f154()
    _, A = load()
    meta = json.loads((F154 / "vectors.json").read_text(encoding="utf-8"))
    ids = sorted(A)
    if meta["ids"] != ids or meta["fingerprint"] != f154.fingerprint(A, ids):
        raise SystemExit("REFUSED: F154's vectors are stale; run scripts\\sprint20_f154_screen.py embed first")
    import numpy as np
    v = np.load(F154 / "vectors.npy")
    lists = f154.neighbours(A, ids, v, K)
    nb = {a: [b for b, _ in lst] for a, lst in lists.items()}
    pairs = sorted({pair_key(a, b) for a, lst in nb.items() for b in lst})
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "near.json").write_text(json.dumps({
        "k": K, "resolver": "scripts/sprint21_f165_rerank.py near", "source": "F154's vectors.npy",
        "source_fingerprint": meta["fingerprint"], "computed_on": date.today().isoformat(),
        "near": nb, "pairs": pairs}), encoding="utf-8")
    print(f"{len(nb)} assertions, nearest {K} each from other papers: {len(pairs)} distinct pairs")
    return 0


# ---------------------------------------------------------------- score

def _texts(A: dict, key: str) -> tuple[str, str]:
    a, b = key.split("|")
    return A[a]["value"], A[b]["value"]


def score(args: list[str]) -> int:
    nf = json.loads((WORK / "near.json").read_text(encoding="utf-8"))
    pairs = nf["pairs"]
    _, A = load()
    src = hashlib.sha256("".join(f"{k}\t{A[k.split('|')[0]]['value']}\t{A[k.split('|')[1]]['value']}\n"
                                 for k in pairs).encode("utf-8")).hexdigest()
    parts = WORK / "scores"
    parts.mkdir(parents=True, exist_ok=True)
    meta_path = WORK / "scores.json"
    if meta_path.exists() and json.loads(meta_path.read_text(encoding="utf-8")).get("fingerprint") == src:
        print(f"scores unchanged ({len(pairs)} pairs, fingerprint {src[:12]}); not computed again")
        return 0
    from fastembed.rerank.cross_encoder import TextCrossEncoder
    enc = TextCrossEncoder(MODEL)
    beat = WORK / "heartbeat.txt"
    t0 = time.time()
    chunks = range(0, len(pairs), CHUNK)
    for i, s in enumerate(chunks):
        out = parts / f"{src[:12]}_{i:04d}.json"
        if out.exists():
            continue
        keys = pairs[s:s + CHUNK]
        got = list(enc.rerank_pairs([_texts(A, k) for k in keys], batch_size=64))
        out.write_text(json.dumps(dict(zip(keys, [round(float(x), 5) for x in got]))), encoding="utf-8")
        done = min(s + CHUNK, len(pairs))
        rate = done / max(time.time() - t0, 1e-9)
        beat.write_text(f"{datetime.now().isoformat(timespec='seconds')} chunk {i + 1}/{len(chunks)}: "
                        f"{done}/{len(pairs)} pairs; {rate:.0f} pairs a second this session\n", encoding="utf-8")
    scores = {}
    for i in range(len(chunks)):
        scores.update(json.loads((parts / f"{src[:12]}_{i:04d}.json").read_text(encoding="utf-8")))
    if set(scores) != set(pairs):
        raise SystemExit(f"REFUSED: {len(set(pairs) - set(scores))} pairs have no score")
    (WORK / "scores_all.json").write_text(json.dumps(scores), encoding="utf-8")
    meta_path.write_text(json.dumps({"model": MODEL, "resolver": "scripts/sprint21_f165_rerank.py score",
                                     "source": "records.value of both sides of each pair in near.json",
                                     "fingerprint": src, "pairs": len(scores),
                                     "computed_on": date.today().isoformat()}), encoding="utf-8")
    print(f"scored {len(scores)} pairs in {(time.time() - t0) / 60:.1f} minutes")
    return 0


def _scored() -> tuple[dict, dict]:
    nf = json.loads((WORK / "near.json").read_text(encoding="utf-8"))
    scores = json.loads((WORK / "scores_all.json").read_text(encoding="utf-8"))
    return nf, scores


# ---------------------------------------------------------------- recall

THRESHOLDS = (8.0, 6.0, 4.0, 2.0, 0.0, -2.0, -4.0)


def recall(args: list[str]) -> int:
    conn, A = load()
    nf, scores = _scored()
    known = f146_checks.known_pairs(conn, A)
    order = ranked(nf["near"], scores)
    got = rerank_ranks(known, order)
    listed = {p for p, r in got.items() if r}
    print(f"{len(known)} known relations between two papers; {len(listed)} of them in some assertion's nearest {K}")
    cosine = {a: [(b, 0.0) for b in lst] for a, lst in nf["near"].items()}  # F154's order, nearest first
    base = rerank_ranks(known, cosine)
    print("top t (each assertion keeps its t first of its nearest 20), reranked against F154's embedding order:")
    for t in TOPS:
        hit = sum(1 for r in got.values() if r and r <= t)
        was = sum(1 for r in base.values() if r and r <= t)
        print(f"  top {t}: reranked recall {pct(hit, len(known))}, embedding order {was}/{len(known)}; "
              f"{pairs_at_top(order, t):,} distinct pairs to judge")
    print("score threshold (every listed pair at a score of T or more):")
    for th in THRESHOLDS:
        hit = sum(1 for p in known if pair_key(*p) in scores and scores[pair_key(*p)] >= th)
        n = sum(1 for s in scores.values() if s >= th)
        print(f"  T = {th:+.1f}: recall {pct(hit, len(known))}; {n:,} pairs to judge")
    for (a, b), r in sorted(got.items(), key=lambda x: x[1] or 10 ** 9):
        s = scores.get(pair_key(a, b))
        print(f"  reranked {r or 'not listed'}" + (f", score {s:+.2f}" if s is not None else "") + f": {a} ~ {b}")
    return 0


# ---------------------------------------------------------------- sample, check, forecast

def draw(scores: dict, floor: float, n: int) -> list[str]:
    """n pairs at a score of `floor` or more, ordered by a fixed hash (the same draw every time)."""
    keep = [k for k, s in scores.items() if s >= floor]
    return sorted(keep, key=lambda k: hashlib.sha256(f"{SEED}|{k}".encode()).hexdigest())[:n]


def _state() -> dict:
    p = WORK / "map_state.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"runs": {}}


def sample(args: list[str]) -> int:
    nums = [a for a in args if a.isdigit()]
    n = int(nums[0]) if nums else 300
    floor = float(args[args.index("--min") + 1])
    _, A = load()
    _, scores = _scored()
    picked = draw(scores, floor, n)
    state = _state()
    print(f"{sum(1 for s in scores.values() if s >= floor):,} pairs at a score of {floor} or more; {len(picked)} drawn "
          f"in {math.ceil(len(picked) / RUN_SIZE)} runs of up to {RUN_SIZE}, each with "
          f"{f146_checks.CONTROLS_PER_RUN} controls")
    if "--write" not in args:
        print("DRY RUN: nothing written. Re-run with --write.")
        return 0
    for i, s in enumerate(range(0, len(picked), RUN_SIZE)):
        run = f"m{i + 1:03d}"
        src = WORK / "map" / "in" / f"{run}.json"
        if src.exists() or run in state["runs"]:
            raise SystemExit(f"REFUSED: {run} exists; a run's input is never rewritten")
        items = [{"id": k, "a": f146_checks.card(A[k.split("|")[0]]), "b": f146_checks.card(A[k.split("|")[1]])}
                 for k in picked[s:s + RUN_SIZE]]
        controls = f146_checks.map_controls(A, f"f165-{run}")
        if any(c["id"] in scores for c, _ in controls):
            raise SystemExit(f"REFUSED: {run}: a control is a listed pair")
        body = sorted(items + [c for c, _ in controls], key=lambda x: f146_checks.sha(run, x["id"]))
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(json.dumps({"run": run, "part": "map", "as_of": date.today().isoformat(), "items": body},
                                  indent=1, ensure_ascii=False), encoding="utf-8")
        state["runs"][run] = {"floor": floor, "items": [x["id"] for x in items],
                              "controls": {c["id"]: want for c, want in controls}, "result": None}
        (WORK / "map_state.json").write_text(json.dumps(state, indent=1), encoding="utf-8")
        print(f"written {src}")
    return 0


def check(args: list[str]) -> int:
    run = args[0]
    state = _state()
    info = state["runs"][run]
    given = json.loads((WORK / "map" / "in" / f"{run}.json").read_text(encoding="utf-8"))["items"]
    out = WORK / "map" / "out" / f"{run}.json"
    try:
        result = json.loads(out.read_text(encoding="utf-8"))
    except ValueError as e:
        result = f"not JSON: {e}"
    found, answered = f146_checks.problems("map", given, result, info["controls"])
    missing = [k for k in info["items"] if k not in answered]
    found += [f"{k}: left out" for k in missing]
    for p in found:
        print(p)
    if isinstance(result, dict):
        real = [result[k] for k in info["items"] if k in result]
        rel = sum(1 for r in real if r.get("verdict") in ("supports", "contradicts"))
        ind = sum(1 for r in real if r.get("verdict") in ("supports", "contradicts") and r.get("independent"))
        print(f"{run}: related {pct(rel, len(real))}; independent and related {ind}")
    print(f"{run}: {len(found)} problems")
    return 1 if found else 0


def forecast(args: list[str]) -> int:
    floor = float(args[args.index("--min") + 1])
    _, scores = _scored()
    n = sum(1 for s in scores.values() if s >= floor)
    runs = math.ceil(n / RUN_SIZE)
    print(f"at a score of {floor} or more: {n:,} pairs; {runs} map runs of {RUN_SIZE}; about "
          f"{n / PAIRS_PER_HOUR:.1f} subagent hours at {PAIRS_PER_HOUR} pairs an hour")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    cmds = {"near": near, "score": score, "recall": recall, "sample": sample, "check": check, "forecast": forecast}
    if not args or args[0] not in cmds:
        print(__doc__)
        return 2
    return cmds[args[0]](args[1:])


if __name__ == "__main__":
    sys.exit(main())
