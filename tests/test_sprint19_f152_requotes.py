"""Sprint 19 Task E (F152; `scripts/sprint19_f152_requotes.py`, INTAKE_WORKFLOW.md section 83): the 18 requoted HIGH
items. The papers and the store live outside the repository, so the plan check is live_store."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _script():
    spec = importlib.util.spec_from_file_location("f152", ROOT / "scripts" / "sprint19_f152_requotes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _script()


def test_the_cyc_items_are_left_to_q8_and_only_quotes_are_decided():
    """Proven red 2026-11-28: with cyc-22-predicates-have-special-hl-support added to the manifest's requotes
    (INJECTED), requotes() raised and this test failed; with "value" added to DECIDED (INJECTED), the last line did."""
    items = G.requotes()
    assert len(items) == 18 and not (G.CYC & set(items))
    assert G.DECIDED == {"citation_context"}


def test_a_quote_holding_a_quote_mark_is_refused():
    """The quote pattern cannot parse a quote holding '"', so its quote would never be checked. Proven red
    2026-11-28: with cited() replaced by one without its quote-mark check (INJECTED), no error was raised."""
    with pytest.raises(ValueError, match="quote mark"):
        G.cited(['say "hi" now please'], "p.1")


@pytest.mark.live_store
def test_every_planned_write_passes_the_quote_check_and_an_altered_quote_is_refused():
    """The test alters lemma-9-walk-eigenvalues' first quote and expects the refusal. Proven red 2026-11-28: with the
    script's require_verbatim replaced by a function that checks nothing (INJECTED), no error was raised."""
    texts: dict[str, str] = {}
    items = G.requotes()
    with G.connect(G.DB_PATH) as conn:
        plan = [G.wanted(conn, rid, item, texts) for rid, item in items.items()]
        assert len(plan) == 18
        rid = "lemma-9-walk-eigenvalues"
        bad = {**items[rid], "quotes": [items[rid]["quotes"][0] + " XYZZY"]}
        with pytest.raises(ValueError, match="not verbatim"):
            G.wanted(conn, rid, bad, texts)
