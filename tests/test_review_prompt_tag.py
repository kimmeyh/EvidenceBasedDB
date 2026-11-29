"""Sprint 19 q10 (INTAKE section 82): a read names the prompt it ran under. `scripts/f117_review.py` chose the tag from
group lists that stopped at Sprint 17, so Sprint 18's groups were finalized as Sprint 15 reads."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("f117_review", ROOT / "scripts" / "f117_review.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


R = _script()


def test_every_sprint19_brief_names_sprint19s_prompt():
    """Proven red 2026-11-28: with the S19_GROUPS branch taken out of later_prompt (INJECTED), g970 and every other
    brief came back as Sprint 15's tag, and this test failed."""
    selected = [s["brief"] for s in json.loads(
        (ROOT / "manifests" / "sprint19_reading_ranking.json").read_text(encoding="utf-8"))["selected"]]
    assert len(selected) == 60 and "g970" in selected
    for g in selected:
        tag, reader = R.later_prompt(g)
        assert tag == R.S19_TAG and "sprint19_f114_reads" in reader, g


def test_the_prompt_a_tag_names_exists():
    """Each reader text names a prompt file that is in the repository."""
    for _, reader in (R.later_prompt("g970"), R.later_prompt("g230"), R.later_prompt("g133-r1")):
        path = reader.split(", ")[-1].rstrip(")")
        assert (ROOT / path).is_file(), path
