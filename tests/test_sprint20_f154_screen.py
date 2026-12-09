"""Sprint 20 Task E (F154, INTAKE_WORKFLOW.md section 88): `scripts/sprint20_f154_screen.py` lists each assertion's
nearest assertions from papers it does not share, and with --same-context only those sharing a context; recall is
counted from either side of a known pair. Vectors here are hand-made, so no embedding model is needed."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("f154", ROOT / "scripts" / "sprint20_f154_screen.py")
f154 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f154)


def _store():
    """a and a2 are one paper's (nearly the same vector); b is another paper's, in another context; c is a third
    paper's, in a's context, and further away than b."""
    A = {"a": {"papers": {"p1"}, "contexts": {"qml"}}, "a2": {"papers": {"p1"}, "contexts": {"qml"}},
         "b": {"papers": {"p2"}, "contexts": {"world"}}, "c": {"papers": {"p3"}, "contexts": {"qml"}}}
    ids = ["a", "a2", "b", "c"]
    v = np.array([[1, 0, 0], [0.99, 0.14, 0], [0.9, 0.43, 0], [0.5, 0, 0.86]], dtype=np.float32)
    return A, ids, v / np.linalg.norm(v, axis=1, keepdims=True)


def test_a_pair_from_one_paper_or_with_no_shared_context_is_never_listed():
    """Proven red 2026-12-04: with the shared-paper test removed from `neighbours` (INJECTED, `not (papers[a] &
    papers[b])` replaced by True in both list comprehensions), a's nearest was a2, its own paper's; with the
    `row[b] > NONE` test removed, the same-context list held b, which shares no context with a."""
    A, ids, v = _store()
    near = f154.neighbours(A, ids, v, kmax=3, block=2)
    assert [n for n, _ in near["a"]] == ["b", "c"]
    same = f154.neighbours(A, ids, v, kmax=3, block=2, same_context=True)
    assert [n for n, _ in same["a"]] == ["c"]


def test_recall_counts_a_known_pair_from_either_side_and_pairs_are_counted_once():
    near = {"a": [("b", 0.9), ("c", 0.5)], "b": [("a", 0.9)], "c": [("a", 0.5)]}
    assert f154.ranks({("a", "c"), ("b", "x")}, near) == {("a", "c"): 1, ("b", "x"): None}
    assert f154.pairs_at(near, 1) == 2 and f154.pairs_at(near, 2) == 2  # a~b and c~a, each once
