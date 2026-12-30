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


def test_every_sprint21_brief_names_sprint21s_prompt():
    """Sprint 21 Task B. Proven red 2026-12-12: with the S21_GROUPS branch taken out of later_prompt (INJECTED),
    g972, the first, came back as Sprint 15's tag."""
    assert len(R.S21_GROUPS) == 60 and R.S21_GROUPS[0] == "g972"
    for g in R.S21_GROUPS:
        tag, reader = R.later_prompt(g)
        assert tag == R.S21_TAG and "sprint21_f114_reads" in reader, g


def test_every_sprint18_group_names_sprint18s_prompt():
    """Sprint 19 q10 = a (2026-11-29): Sprint 18's 28 groups, re-finalized, name Sprint 18's prompt, and each signed
    review file names it too (corrected by scripts/sprint19_q10_reader_correction.py, the old tag kept under
    "corrected"). Proven red 2026-11-30: with the S18_GROUPS branch taken out of later_prompt (INJECTED), g296-r1, the
    first, came back as Sprint 15's tag."""
    assert len(R.S18_GROUPS) == 28
    for g in R.S18_GROUPS:
        tag, reader = R.later_prompt(g)
        assert tag == R.S18_TAG and "sprint18_f114_reads" in reader, g
        review = json.loads((ROOT / "manifests" / "sprint13_g_reviews" / f"{g}.json").read_text(encoding="utf-8"))
        assert (review["tag"], review["reader"]) == (R.S18_TAG, R.S18_READER), g
        assert review["corrected"]["was_tag"] == R.S15_TAG, g


def test_no_reviewed_group_after_sprint17_names_sprint15s_tag():
    """Sprint 15's reads were reviewed by 2026-11-04 (snapshot); a later review naming its tag fell through."""
    for path in (ROOT / "manifests" / "sprint13_g_reviews").glob("g*.json"):
        review = json.loads(path.read_text(encoding="utf-8"))
        if review["reviewed_on"] > "2026-11-10":
            assert R.S15_TAG not in (review.get("tag"), *review.get("tags", {}).values()), path.name


def test_the_prompt_a_tag_names_exists():
    """Each reader text names a prompt file that is in the repository."""
    for _, reader in (R.later_prompt("g970"), R.later_prompt("g511"), R.later_prompt("g230"),
                      R.later_prompt("g133-r1")):
        path = reader.split(", ")[-1].rstrip(")")
        assert (ROOT / path).is_file(), path
