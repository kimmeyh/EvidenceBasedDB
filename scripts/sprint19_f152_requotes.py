#!/usr/bin/env python3
"""Sprint 19 Task E (F152): new quotes for 18 of the 20 HIGH assertions F146's audit found "not held" (intake
section 79). Each was re-read in its paper; the quotes that hold the value are in
`manifests/sprint19_f152_requotes.json`. Each quote is ADDED to the stored ones, once (`with_added`); the value and
the grade are unchanged. The quote check runs on the whole result, value included, before any write.

The other 2 (cyc-2009-thirteen-weighted-strategic-heuristics, cyc-22-predicates-have-special-hl-support) come from
code, not from a paper: q8 in docs/sprints/SPRINT_19_DECISIONS.md. This script does not touch them.

Only citation_context is decided; F147's `sync_decided_assertion` refuses any other changed field.

    python scripts/sprint19_f152_requotes.py           # dry run: quotes checked, nothing written
    python scripts/sprint19_f152_requotes.py --apply   # verified backup first; a second apply writes nothing
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from store import connect, script_paths  # noqa: E402
from store.backup import backup_before_write  # noqa: E402
from store.ingest import sync_decided_assertion  # noqa: E402
from store.quotes import require_edit_basis, require_verbatim, source_text  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT, DB_PATH, _ = script_paths(__file__)
_spec = importlib.util.spec_from_file_location("q23", ROOT / "scripts" / "sprint17_q23_corrections.py")
q23 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q23)

MANIFEST = ROOT / "manifests" / "sprint19_f152_requotes.json"
TODAY = "2026-11-28"
NOTE = (f"{TODAY} (Sprint 19 Task E, F152): quotes added that hold the value, after F146's audit found it not held "
        "(INTAKE_WORKFLOW.md section 83); scripts/sprint19_f152_requotes.py")
DECIDED = {"citation_context"}
# The re-check (2026-11-28) found gc-lemma-6-13's value wrong in one detail; its corrected value is decided too.
DECIDED_VALUE = {"citation_context", "value"}
CYC = {"cyc-2009-thirteen-weighted-strategic-heuristics", "cyc-22-predicates-have-special-hl-support"}


def requotes() -> dict[str, dict]:
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))["requotes"]
    if CYC & set(items):
        raise ValueError(f"{sorted(CYC & set(items))}: the Cyc items are q8's, not this script's")
    return items


def cited(quotes: list[str], anchor: str) -> list[str]:
    """Each quote in the store's form, '"quote" (anchor)'."""
    for q in quotes:
        if '"' in q:
            raise ValueError(f"a quote holds a quote mark, which the quote pattern cannot parse: {q[:60]!r}")
    return [f'"{q}" ({anchor})' for q in quotes]


def wanted(conn, rid: str, item: dict, texts: dict[str, str]):
    """The requoted assertion and the quote check that licenses its write."""
    a = q23.stored_assertion(conn, rid)
    if a.certainty != "high":
        raise ValueError(f"{rid}: stored {a.certainty}, not HIGH; F152 holds HIGH items only")
    if not a.provenance.startswith(item["paper"]):
        raise ValueError(f"{rid}: provenance {a.provenance!r} does not name {item['paper']}")
    pdf = q23.paper_pdf(conn, a.provenance)
    text = texts.setdefault(pdf, source_text(pdf))
    added = cited(item["quotes"], item["anchor"])
    later = item.get("added_after_recheck")  # the re-check's "held in part" items, fixed 2026-11-28
    if later:
        added += cited(later["quotes"], later["anchor"])
        if "value" in later:  # a corrected value names the passages it restates, each verbatim (Sprint 10 I1)
            require_edit_basis(rid, later["value"], later["value_basis"], text)
            a.value = later["value"]
    a.citation_context = q23.with_added(a.citation_context, added)
    return a, require_verbatim(rid, a.citation_context, text, value=a.value)


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    texts: dict[str, str] = {}
    items = requotes()
    with connect(DB_PATH) as conn:
        plan = [wanted(conn, rid, item, texts) for rid, item in items.items()]  # every check before any write
    print(f"{len(plan)} assertions checked: every quote verbatim in its PDF, every figure of the value quoted")
    for a, _ in plan:
        print(f"{'sync' if apply else 'would sync'} {a.id}")
    if not apply:
        return 0
    backup_before_write(DB_PATH, "Sprint 19 F152 requotes")
    with connect(DB_PATH) as conn:
        for (a, verified), item in zip(plan, items.values()):
            decided = DECIDED_VALUE if "value" in item.get("added_after_recheck", {}) else DECIDED
            changed = sync_decided_assertion(conn, a, verified, NOTE, TODAY, decided)
            print(f"{a.id}: {', '.join(changed) if changed else 'already as wanted'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
