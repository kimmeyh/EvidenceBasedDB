#!/usr/bin/env python3
"""Sprint 21 Manual Validation q9 = c (team lead, 2026-12-14: "c and target the unread papers for the next sprint"):
the 7 stored HIGHs whose proof takes a step from another paper stay HIGH, as stored.

Three of the 7 are rewritten by `full_read_apply.py` from their reviews (each review now grades it HIGH, "proved
result", with the decision). The other 4 are confirmed rows the apply does not rewrite, so their grade is written
here, from the same review entry (the apply's dry run named them, 3 at its first run and the fourth at its second):

- shallow-circuit-learning-poly-time (g161-r3)
- vqc-qsvm-solve-k-forrelation (g167-r1)
- qelm-exponential-concentration (g282-r1)
- pqc-can-fit-arbitrary-labels-theorem (g748)

Only certainty and certainty_reasons are decided; F147's `sync_decided_assertion` refuses any other changed field.
Value and quotes are unchanged; the quote check runs again before the write, as every write requires.

    .venv/Scripts/python.exe scripts/sprint21_mv_q9_grades.py           # dry run: quotes checked, nothing written
    .venv/Scripts/python.exe scripts/sprint21_mv_q9_grades.py --apply   # verified backup first; a second apply
                                                                        # writes nothing
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from store import connect, script_paths  # noqa: E402
from store.backup import backup_before_write  # noqa: E402
from store.grading import grade, high_grades, low_grade  # noqa: E402
from store.ingest import sync_decided_assertion  # noqa: E402
from store.quotes import require_verbatim, source_text  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT, DB_PATH, _ = script_paths(__file__)
_spec = importlib.util.spec_from_file_location("q23", ROOT / "scripts" / "sprint17_q23_corrections.py")
q23 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(q23)

TODAY = "2026-12-14"
NOTE = (f"{TODAY} (Sprint 21 Manual Validation, q9 = c): kept HIGH as stored; the paper the proof takes its step "
        "from is targeted for a read in Sprint 22; scripts/sprint21_mv_q9_grades.py")
GROUPS = {
    "shallow-circuit-learning-poly-time": "g161-r3",
    "vqc-qsvm-solve-k-forrelation": "g167-r1",
    "qelm-exponential-concentration": "g282-r1",
    "pqc-can-fit-arbitrary-labels-theorem": "g748",
}
DECIDED = {"certainty", "certainty_reasons"}


def review_high(rid: str) -> tuple[str, str]:
    """The (basis, why) the review records for `rid`, which must carry the q9 = c decision."""
    review = json.loads((ROOT / "manifests" / "sprint13_g_reviews" / f"{GROUPS[rid]}.json").read_text(encoding="utf-8"))
    basis, why = review["graded_high"][rid]
    if "q9 = c" not in why:
        raise ValueError(f"{rid}: its review does not record q9 = c: {why!r}")
    return basis, why


def wanted(conn, rid: str, texts: dict[str, str]):
    """The regraded assertion and the quote check that licenses its write."""
    a = q23.stored_assertion(conn, rid)
    pdf = q23.paper_pdf(conn, a.provenance)
    text = texts.setdefault(pdf, source_text(pdf))
    a.certainty, a.certainty_reasons = grade(rid, high_grades({rid: review_high(rid)}),
                                             otherwise=low_grade("authors' claim"))
    return a, require_verbatim(rid, a.citation_context, text, value=a.value)


def main(argv: list[str]) -> int:
    apply = "--apply" in argv
    texts: dict[str, str] = {}
    with connect(DB_PATH) as conn:
        plan = [wanted(conn, rid, texts) for rid in GROUPS]  # every check before any write
    print(f"{len(plan)} assertions checked: every quote verbatim in its PDF")
    for a, _ in plan:
        print(f"{'sync' if apply else 'would sync'} {a.id}: {a.certainty}, {a.certainty_reasons}")
    if not apply:
        return 0
    backup_before_write(DB_PATH, "Sprint 21 q9 grades")
    with connect(DB_PATH) as conn:
        for a, verified in plan:
            changed = sync_decided_assertion(conn, a, verified, NOTE, TODAY, DECIDED)
            print(f"{a.id}: {', '.join(changed) if changed else 'already as wanted'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
