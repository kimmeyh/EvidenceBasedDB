"""Sprint 21 Task C (F167): the wrong-"held" count compares an audit's verdict with the paper-open truth pass.

Proven red 2026-12-12 by injection: `wrong_held` counting every "held" item, "cannot tell" included, in its
denominator made the last test fail ((2, 3) for (1, 2)); skipping the quote check in `parts_problems` made the
second fail (0 problems for a made-up quote).
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("f167", ROOT / "scripts" / "sprint21_f167_audit.py")
f167 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(f167)


def test_a_held_verdict_on_a_short_or_overstated_item_is_wrong():
    truth = {"a": f167.HOLD, "b": f167.SHORT, "c": f167.MORE, "d": f167.HOLD}
    audit = {"a": "held", "b": "held", "c": "held", "d": "held in part"}
    assert f167.wrong_held(truth, audit) == (2, 3)


def test_a_held_part_must_quote_the_items_own_quotes():
    given = [{"id": "a", "quotes": '"the bound holds for n > 2" (p.3)'}]
    ok = {"a": {"verdict": "held", "why": "w", "parts": [{"part": "bound", "quote": "the bound holds"}]}}
    assert f167.parts_problems(given, ok) == []
    made_up = {"a": {"verdict": "held", "why": "w", "parts": [{"part": "n", "quote": "for all n"}]}}
    assert len(f167.parts_problems(given, made_up)) == 1
    assert len(f167.parts_problems(given, {"a": {"verdict": "held", "why": "w"}})) == 1
    assert f167.parts_problems(given, {"a": {"verdict": "held in part", "why": "w"}}) == []


PART_RULE = ("split the value into its parts", "A quote that stops before a word states nothing after", '"parts"')


def part_rule_missing(prompt: Path) -> list[str]:
    text = prompt.read_text(encoding="utf-8").split("\n---\n", 1)[1]
    return [w for w in PART_RULE if w not in text]


def test_the_f167_audit_prompt_asks_for_a_quote_per_part_and_sprint_18s_does_not():
    """F167: the Sprint 18 prompt judged the value whole, and called 17 of 80 part-held items "held". The second
    assertion is the built-in red: the same check fails on the prompt that ran before the rule."""
    assert part_rule_missing(ROOT / "manifests" / "sprint21_f167" / "AUDIT_PROMPT.md") == []
    assert part_rule_missing(ROOT / "manifests" / "sprint18_f146" / "AUDIT_PROMPT.md") == list(PART_RULE)


def test_an_item_the_truth_pass_could_not_tell_is_left_out():
    truth = {"a": f167.CANNOT, "b": f167.SHORT, "c": f167.HOLD}
    audit = {"a": "held", "b": "held", "c": "held"}
    assert f167.wrong_held(truth, audit) == (1, 2)
