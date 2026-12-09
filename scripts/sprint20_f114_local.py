#!/usr/bin/env python3
r"""Sprint 20 Task A step 3 (F114, 60 papers from the one list, and F163 as the 61st): the selection and the briefs.

Sprint 19's selection (`scripts/sprint19_f114_local.py`) with four changes, each from INTAKE_WORKFLOW.md section 86:

- **A web page is read from its bundle** (section 85, q3 = a): a record `scripts/sprint20_page_bundles.py` bundles
  gets the bundle as its brief's `file`, so its images and linked documents are read and quotes from them checked.
- **A second read gets its own name.** A paper whose ledger group was already read and applied under the group's
  name (the 4 QCi pages Sprint 19 read in part) is read again under `<g>-rN`, N the next free, and is marked
  `second_read_of` in the selection, so `scripts/part_groups.py` treats it as a part and never takes its record out
  of the group's first read. A paper of a group of several gets `<g>-rN` too, as in Sprint 19.
- **Named skips.** `SKIP` holds a paper the coordinator decided is not read again, with why (the space-logistics
  page: its one document is a version of a paper read in full).
- **The 61st** (team lead, 2026-12-04): F163's record is added after the 60 from the list.

The selection is saved once in `manifests/sprint20_reading_selection.json` (`selected`, `skipped`); later runs keep
it, and a brief handed to a reader is never rewritten.

    python scripts/sprint20_f114_local.py           # what would be selected and written
    python scripts/sprint20_f114_local.py --write   # the selection, the briefs and each brief's telemetry file
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import read_telemetry  # noqa: E402
import reading_list as rl  # noqa: E402


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


g_ledger = _load("g_ledger", "sprint13_g_ledger.py")
s19 = _load("s19_local", "sprint19_f114_local.py")
bundles = _load("page_bundles", "sprint20_page_bundles.py")

SELECTION = ROOT / "manifests" / "sprint20_reading_selection.json"
LOCAL = s19.LOCAL
TOTAL = 60
EXTRA = ["mancilla-2026-bar-quantum-credit-models-substack"]  # F163, the team lead's 61st (2026-12-04)
SKIP = {
    "qci-applications-quantum-assisted-space-logistics-mission-planning":
        "its saved page holds the site's menus and no article; its one linked document, the SciTech 2025 PDF, is a "
        "version of bahengam-2025-quantum-assisted-space-logistics-mission (arXiv 2501.05046, read in full; 80% of "
        "the words match), so its claims are that record's (INTAKE_WORKFLOW.md section 86)",
}


def bundle_file(rid: str) -> str:
    path = bundles.OUT / f"{rid}.md"
    return str(path) if path.is_file() else ""


def unreadable(row: dict, P: dict[str, dict]) -> str | None:
    if row["record_id"] in SKIP:
        return SKIP[row["record_id"]]
    if bundle_file(row["record_id"]):
        return None
    return s19.unreadable(row, P)


def brief_names(selected: list[dict], L: dict, briefs: Path = LOCAL / "briefs",
                reads: Path = LOCAL / "reads") -> dict[str, tuple[str, str]]:
    """record id -> (brief name, the group it reads again or ""). A one-paper group not yet read keeps its own name;
    a group read before under its own name, or a group of several, gets `<g>-rN`, N the next free."""
    groups = rl.ledger_groups(L)
    taken = {p.stem for p in Path(briefs).glob("g*.json")}
    out = {}
    for x in selected:
        g = x["group"]
        read_before = (Path(reads) / f"group_{g}.json").exists()
        if len(groups[g]) == 1 and not read_before and g not in taken:
            out[x["record_id"]] = (g, "")
            taken.add(g)
            continue
        n = 1
        while f"{g}-r{n}" in taken:
            n += 1
        taken.add(f"{g}-r{n}")
        out[x["record_id"]] = (f"{g}-r{n}", g if read_before else "")
    return out


def select(rows: list[dict], P: dict[str, dict], total: int = TOTAL) -> tuple[list[dict], list[dict]]:
    chosen, skipped = [], []
    for x in rows:
        if len(chosen) == total:
            break
        if x["record_id"] in EXTRA:
            continue  # added after the 60
        why = unreadable(x, P)
        if why:
            skipped.append({"record_id": x["record_id"], "why": why})
        else:
            chosen.append(x)
    return chosen, skipped


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    write = "--write" in args
    L = json.loads(rl.LEDGER.read_text(encoding="utf-8"))
    with rl.read_only() as conn:
        P = rl.papers(conn)
        if SELECTION.exists():
            saved = json.loads(SELECTION.read_text(encoding="utf-8"))
            selected = saved["selected"]
            print(f"the selection is saved ({len(selected)} papers, {len(saved['skipped'])} skipped); kept")
        else:
            rows = rl.rows(L, P, rl.load_ranking(), rl.group_read_files())
            chosen, skipped = select(rows, P)
            extra = [x for x in rows if x["record_id"] in EXTRA]
            if len(extra) != len(EXTRA):
                print(f"the 61st is not on the list: {sorted(set(EXTRA) - {x['record_id'] for x in extra})}")
                return 1
            chosen += extra
            names = brief_names(chosen, L)
            selected = [{"record_id": x["record_id"], "group": x["group"], "brief": names[x["record_id"]][0],
                         **({"second_read_of": names[x["record_id"]][1]} if names[x["record_id"]][1] else {})}
                        for x in chosen]
            for s in skipped:
                print(f"skip {s['record_id']}: {s['why']}")
            if len(selected) < TOTAL + len(EXTRA):
                print(f"only {len(selected)} papers can be read; nothing written")
                return 1
            if write:
                SELECTION.write_text(json.dumps({
                    "rule": "Sprint 20 Task A (F114, q3 = a, F163): scripts/sprint20_f114_local.py; "
                            "INTAKE_WORKFLOW.md section 86",
                    "selected": selected, "skipped": skipped}, indent=1, ensure_ascii=False) + "\n",
                    encoding="utf-8")
        for i, s in enumerate(selected, 1):
            path = LOCAL / "briefs" / f"{s['brief']}.json"
            if path.exists():
                held = [r["record_id"] for r in json.loads(path.read_text(encoding="utf-8"))["records"]]
                if held != [s["record_id"]]:
                    raise ValueError(f"{path.name} holds other records than this selection; look again")
                print(f"{i}. exists {path.name}: {s['record_id']}")
                continue
            f = bundle_file(s["record_id"]) or rl.local_copy(P[s["record_id"]]["access"])
            again = f" (second read of {s['second_read_of']})" if s.get("second_read_of") else ""
            print(f"{i}. {'write' if write else 'would write'} {path.name}: {s['record_id']}{again} <- {Path(f).name}")
            if write:
                brief = {"group": s["brief"], "records": [{"record_id": s["record_id"], "file": f,
                                                           "stored_assertions": g_ledger.stored_assertions(
                                                               conn, s["record_id"])}]}
                path.write_text(json.dumps(brief, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
                if not read_telemetry.path(s["brief"]).exists():
                    read_telemetry.start(s["brief"], brief)
    print(f"{len(selected)} papers selected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
