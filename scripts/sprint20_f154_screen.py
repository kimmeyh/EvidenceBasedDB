#!/usr/bin/env python3
r"""Sprint 20 Task E (F154, q4 = a): a meaning-based pair screen for the agreement map (INTAKE_WORKFLOW.md section 88).

Each assertion's value is embedded with fastembed (`BAAI/bge-small-en-v1.5`, local, on the CPU, no API spend); for
each assertion its nearest assertions from papers it does not share are listed; recall is measured on the store's
own judged relations between two papers (`f146_checks.known_pairs`), and the cost is counted: how many distinct
pairs the map would have to judge at each cut-off. Read-only on the store; it writes only under WORK, outside git.

Run with the F154 venv's Python, which has fastembed and numpy (the system Python has neither):

    D:\Data\Harold\EvidenceBasedDB\work\f154\venv\Scripts\python.exe scripts\sprint20_f154_screen.py embed
    ...python.exe scripts\sprint20_f154_screen.py recall [--same-context]
    ...python.exe scripts\sprint20_f154_screen.py sample N [--same-context]

`embed` stores the vectors with what they were computed from (resolver, source, a SHA-256 of every id and value,
date) and computes them again only when that fingerprint changes (ADR-0004 A11: computed, then stored).
`--same-context` compares only assertions that share a context, as Sprint 18's word-overlap screen did.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
import sys
from datetime import date
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import f146_checks  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

WORK = Path(r"D:\Data\Harold\EvidenceBasedDB\work\f154")
STORE = "file:///D:/Data/Harold/EvidenceBasedDB/store/evidence.db?mode=ro"
MODEL = "BAAI/bge-small-en-v1.5"
KS = (1, 5, 10, 20, 50)
SEED = "F154-sprint20-2026-12-04"
NONE = -2.0  # the score of a pair that may not be listed (itself, or no context shared under --same-context)


def load():
    conn = sqlite3.connect(STORE, uri=True)
    A = f146_checks.assertions(conn)
    return conn, A, sorted(A)


def fingerprint(A: dict, ids: list[str]) -> str:
    h = hashlib.sha256()
    for i in ids:
        h.update(f"{i}\t{A[i]['value']}\n".encode("utf-8"))
    return h.hexdigest()


def embed(args: list[str]) -> int:
    _, A, ids = load()
    fp = fingerprint(A, ids)
    meta_path = WORK / "vectors.json"
    if meta_path.exists() and json.loads(meta_path.read_text(encoding="utf-8"))["fingerprint"] == fp:
        print(f"vectors unchanged ({len(ids)} assertions, fingerprint {fp[:12]}); not computed again")
        return 0
    from fastembed import TextEmbedding
    v = np.array(list(TextEmbedding(MODEL).embed([A[i]["value"] for i in ids])), dtype=np.float32)
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    np.save(WORK / "vectors.npy", v)
    meta_path.write_text(json.dumps({"model": MODEL, "resolver": "scripts/sprint20_f154_screen.py embed",
                                     "source": "records.value of every assertion, by id", "fingerprint": fp,
                                     "computed_on": date.today().isoformat(), "ids": ids}), encoding="utf-8")
    print(f"embedded {len(ids)} assertions, shape {v.shape}")
    return 0


def neighbours(A: dict, ids: list[str], v: np.ndarray, kmax: int, block: int = 2048,
               same_context: bool = False) -> dict[str, list]:
    """id -> its kmax nearest assertions from papers it does not share, as (id, cosine), nearest first. With
    same_context, only assertions that share a context; a pair that may not be listed is never listed, even when
    fewer than kmax remain."""
    papers = [frozenset(A[i]["papers"]) for i in ids]
    if same_context:
        names = sorted({c for i in ids for c in A[i]["contexts"]})
        col = {n: j for j, n in enumerate(names)}
        cx = np.zeros((len(ids), len(names)), dtype=np.float32)
        for a, i in enumerate(ids):
            for c in A[i]["contexts"]:
                cx[a, col[c]] = 1
    out = {}
    for s in range(0, len(ids), block):
        sims = v[s:s + block] @ v.T
        if same_context:
            sims[(cx[s:s + block] @ cx.T) == 0] = NONE
        for r in range(sims.shape[0]):
            a = s + r
            row = sims[r]
            row[a] = NONE
            take = min(kmax * 4, len(ids) - 1)
            order = np.argpartition(-row, take)[:take]
            order = order[np.argsort(-row[order])]
            got = [b for b in order if row[b] > NONE and not (papers[a] & papers[b])][:kmax]
            if len(got) < kmax:  # many neighbours shared a paper: take the full row
                got = [b for b in np.argsort(-row) if row[b] > NONE and not (papers[a] & papers[b])][:kmax]
            out[ids[a]] = [(ids[b], float(row[b])) for b in got]
    return out


def ranks(known: set, near: dict) -> dict[tuple, int | None]:
    """Each known pair's best rank from either side, or None when neither lists the other."""
    out = {}
    for a, b in known:
        rs = [lst.index(y) + 1 for x, y in ((a, b), (b, a)) for lst in [[n for n, _ in near.get(x, [])]] if y in lst]
        out[(a, b)] = min(rs) if rs else None
    return out


def pairs_at(near: dict, k: int) -> int:
    """How many distinct pairs a map would judge if each assertion sent its k nearest."""
    return len({tuple(sorted((a, b))) for a, lst in near.items() for b, _ in lst[:k]})


def _near_path(same: bool) -> Path:
    return WORK / ("near_same_context.json" if same else "near.json")


def recall(args: list[str]) -> int:
    conn, A, _ = load()
    meta = json.loads((WORK / "vectors.json").read_text(encoding="utf-8"))
    if meta["fingerprint"] != fingerprint(A, meta["ids"]) or set(meta["ids"]) != set(A):
        raise SystemExit("REFUSED: the store's assertions changed since the vectors were computed; run embed")
    ids, v = meta["ids"], np.load(WORK / "vectors.npy")
    same = "--same-context" in args
    known = f146_checks.known_pairs(conn, A)
    near = neighbours(A, ids, v, max(KS), same_context=same)
    got = ranks(known, near)
    print("setting:", "only assertions sharing a context" if same else "every assertion of another paper")
    print(f"{len(known)} known relations between two papers; {len(ids)} assertions embedded")
    for k in KS:
        hit = sum(1 for r in got.values() if r and r <= k)
        print(f"  k = {k}: recall {hit}/{len(known)}; {pairs_at(near, k)} distinct pairs to judge")
    for (a, b), r in sorted(got.items(), key=lambda x: x[1] or 10 ** 9):
        print(f"  rank {r or 'over ' + str(max(KS))}: {a} ~ {b}")
    _near_path(same).write_text(json.dumps(near), encoding="utf-8")
    return 0


def sample(args: list[str]) -> int:
    """N pairs drawn by a fixed rule: from each assertion's nearest (top-1), or with --min C from every listed pair at
    a cosine of C or more."""
    same = "--same-context" in args
    nums = [a for a in args if a.isdigit()]
    n = int(nums[0]) if nums else 50
    near = json.loads(_near_path(same).read_text(encoding="utf-8"))
    if "--min" in args:
        floor = float(args[args.index("--min") + 1])
        pairs = {tuple(sorted((a, b))): c for a, lst in near.items() for b, c in lst if c >= floor}
    else:
        floor = None
        pairs = {tuple(sorted((a, lst[0][0]))): lst[0][1] for a, lst in near.items() if lst}
    order = sorted(pairs, key=lambda p: hashlib.sha256(f"{SEED}|{p[0]}|{p[1]}".encode()).hexdigest())[:n]
    _, A, _ = load()
    items = [{"pair": f"p{i + 1:03d}", "a": a, "a_value": A[a]["value"], "b": b, "b_value": A[b]["value"],
              "cosine": round(pairs[(a, b)], 4)} for i, (a, b) in enumerate(order)]
    out = WORK / f"sample{'_same_context' if same else ''}{f'_min{floor}' if floor else ''}.json"
    out.write_text(json.dumps(items, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{len(pairs)} distinct {'pairs at cosine ' + str(floor) + ' or more' if floor else 'top-1 pairs'}; "
          f"{len(items)} drawn to {out}")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    cmds = {"embed": embed, "recall": recall, "sample": sample}
    if args[:1] and args[0] in cmds:
        return cmds[args[0]](args[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
