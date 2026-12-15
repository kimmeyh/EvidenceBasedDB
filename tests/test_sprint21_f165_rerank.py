"""Sprint 21 Task E (F165): the rerank's counting rules.

Each guard below was proven red by injection on 2026-12-13 and restored:
- the Wilson interval: centering it on k/n (a Wald interval) gave a lower bound below 0 for 1 of 24, and the test
  went red;
- the reranked rank: taking the cosine order instead of the score order gave the known pair rank 3, and the test went
  red;
- the best rank from either side: reading only the first side gave None, and the test went red;
- the draw: ordering the kept pairs by score instead of by a fixed hash made the draw change when the scores did,
  and the test went red.
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("f165", ROOT / "scripts" / "sprint21_f165_rerank.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_wilson_interval_stays_in_zero_to_one_and_matches_a_known_value():
    m = _mod()
    lo, hi = m.wilson(1, 24)
    assert 0.0 < lo < 0.01 and 0.20 < hi < 0.21  # 1/24: 0.7% to 20.2%
    lo, hi = m.wilson(0, 24)
    assert lo == 0.0 and 0.13 < hi < 0.15


def test_the_rerank_orders_by_the_cross_encoder_score_not_the_cosine():
    m = _mod()
    near = {"a": ["x", "y", "k"]}  # the cosine order: k is third
    scores = {m.pair_key("a", "x"): -3.0, m.pair_key("a", "y"): 1.0, m.pair_key("a", "k"): 5.0}
    order = m.ranked(near, scores)
    assert [b for b, _ in order["a"]] == ["k", "y", "x"]
    assert m.rerank_ranks({("a", "k")}, order) == {("a", "k"): 1}


def test_a_known_pair_takes_its_best_rank_from_either_side():
    m = _mod()
    order = {"a": [("x", 2.0)], "k": [("y", 3.0), ("a", 1.0)]}  # only k lists a
    assert m.rerank_ranks({("a", "k")}, order) == {("a", "k"): 2}
    assert m.rerank_ranks({("a", "z")}, order) == {("a", "z"): None}


def test_the_draw_is_fixed_and_does_not_depend_on_the_scores_above_the_floor():
    m = _mod()
    scores = {f"p{i}|q{i}": float(i % 7) for i in range(200)}
    first = m.draw(scores, 3.0, 20)
    changed = dict(scores, **{k: 100.0 - v - i / 1000 for i, (k, v) in enumerate(scores.items()) if v >= 3.0})
    assert m.draw(changed, 3.0, 20) == first
    assert all(scores[k] >= 3.0 for k in first)
