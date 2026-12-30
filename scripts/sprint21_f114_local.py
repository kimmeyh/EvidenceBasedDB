#!/usr/bin/env python3
r"""Sprint 21 Task B (F114, 60 papers): the selection and the briefs (INTAKE_WORKFLOW.md section 89).

Sprint 20's selection (`scripts/sprint20_f114_local.py`) with three changes:

- **No 61st.** The 4 papers step 2 entered from Christophe Pere's list are first in the ranking manifest's `first`
  list, so they are the first 4 of the 60.
- **The space-logistics page is skipped again**, with Sprint 20's reason (section 86), kept in `SKIP`.
- **The selection is saved in its own file**, `manifests/sprint21_reading_selection.json`.

Everything else is Sprint 20's: a web page with a bundle is read from it, a group read before under its own name is
read again as `<g>-rN` and marked `second_read_of`, and a brief handed to a reader is never rewritten.

    python scripts/sprint21_f114_local.py           # what would be selected and written
    python scripts/sprint21_f114_local.py --write   # the selection, the briefs and each brief's telemetry file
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
s20 = _load("s20_local", "sprint20_f114_local.py")

SELECTION = ROOT / "manifests" / "sprint21_reading_selection.json"
LOCAL = s20.LOCAL
TOTAL = 60
SKIP = dict(s20.SKIP)  # the space-logistics page, section 86's reason


def unreadable(row: dict, P: dict[str, dict]) -> str | None:
    if row["record_id"] in SKIP:
        return SKIP[row["record_id"]]
    if s20.bundle_file(row["record_id"]):
        return None
    return s20.s19.unreadable(row, P)


def select(rows: list[dict], P: dict[str, dict], total: int = TOTAL) -> tuple[list[dict], list[dict]]:
    chosen, skipped = [], []
    for x in rows:
        if len(chosen) == total:
            break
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
            names = s20.brief_names(chosen, L)
            selected = [{"record_id": x["record_id"], "group": x["group"], "brief": names[x["record_id"]][0],
                         **({"second_read_of": names[x["record_id"]][1]} if names[x["record_id"]][1] else {})}
                        for x in chosen]
            for s in skipped:
                print(f"skip {s['record_id']}: {s['why']}")
            if len(selected) < TOTAL:
                print(f"only {len(selected)} papers can be read; nothing written")
                return 1
            if write:
                SELECTION.write_text(json.dumps({
                    "rule": "Sprint 21 Task B (F114): scripts/sprint21_f114_local.py; INTAKE_WORKFLOW.md section 89",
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
            f = s20.bundle_file(s["record_id"]) or rl.local_copy(P[s["record_id"]]["access"])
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
