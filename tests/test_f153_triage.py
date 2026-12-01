"""F153 (Sprint 19 Task F): the triage sample is spread across the audit's runs, drawn again the same, and a result
that gets a control wrong or leaves an item out is flagged.

Proven red by injection, 2026-11-25: with `allocate` giving every item to the largest run, the spread test failed;
with the control check cut from `problems`, the control test failed. Restored, green.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import f153_triage as t  # noqa: E402


def _pool():
    return {f"a{r:03d}": [{"id": f"x{r}-{i}", "value": "v", "quotes": "q", "provenance": f"p{r}-{i}, s"}
                         for i in range(n)] for r, n in ((1, 120), (2, 31), (3, 60), (4, 90))}


def test_the_sample_is_spread_by_run_and_drawn_again_the_same():
    pool = _pool()
    take = t.allocate({r: len(v) for r, v in pool.items()}, 100)
    assert sum(take.values()) == 100 and all(take.values())
    assert take["a001"] > take["a004"] > take["a003"] > take["a002"]
    a, b = t.sample(pool, 100), t.sample(pool, 100)
    assert [x["id"] for x in a] == [x["id"] for x in b] and len({x["id"] for x in a}) == 100
    assert [x["id"] for x in t.sample(pool, 100, seed="other")] != [x["id"] for x in a]


def test_a_wrong_control_or_a_missing_item_is_flagged():
    given = {"items": [{"id": "a"}, {"id": "b"}, {"id": "c-1"}], "controls": {"c-1": "real overstatement"}}
    ok = {"a": {"class": "wording only", "why": "x"}, "b": {"class": "reader wrong", "why": "y"},
          "c-1": {"class": "real overstatement", "why": "z"}}
    assert t.problems(given, ok) == []
    bad = dict(ok, **{"c-1": {"class": "wording only", "why": "z"}})
    assert any("a control" in p for p in t.problems(given, bad))
    assert "b: left out" in t.problems(given, {k: v for k, v in ok.items() if k != "b"})
    assert any("class must be" in p for p in t.problems(given, dict(ok, a={"class": "fine", "why": "x"})))


def test_pass_two_flags_a_wrong_hidden_control_of_either_kind_and_a_short_class_without_its_source_quote():
    given = {"items": [{"id": "a"}, {"id": "h"}, {"id": "m"}]}
    controls = {"h": "quotes hold it", "m": "value says more than the source"}
    ok = {"a": {"class": "quotes too short", "why": "x", "source_quote": "the paper says it"},
          "h": {"class": "quotes hold it", "why": "y"}, "m": {"class": "value says more than the source", "why": "z"}}
    assert t.source_problems(given, ok, controls) == []
    one_answer = {k: {"class": "value says more than the source", "why": "w"} for k in ok}
    assert [p for p in t.source_problems(given, one_answer, controls) if p.startswith("control")] == [
        "control h: answered 'value says more than the source'"]
    assert any("source_quote" in p for p in t.source_problems(given, dict(ok, a={"class": "quotes too short",
                                                                                   "why": "x"}), controls))


def test_wilson_interval():
    lo, hi = t.wilson(20, 100)
    assert round(lo, 3) == 0.133 and round(hi, 3) == 0.289
