#!/usr/bin/env python3
"""Sprint 19 q10 = a (team lead, 2026-11-29): Sprint 18's 28 reviewed groups name the prompt they ran under.

`scripts/f117_review.py` chose a read's tag and reader prompt from group lists that stopped at Sprint 17, so Sprint
18's 28 groups were finalized as "Sprint 15 Task H" reads under `manifests/sprint15_f114_reads/READER_PROMPT.md`, and
the 2026-11-21 apply wrote that into the history of every record it touched. Their reads ran under
`manifests/sprint18_f114_reads/READER_PROMPT.md` (committed d9ec0b2, before the reads). Values and quotes are not
affected. INTAKE_WORKFLOW.md section 82.

One correction, in three places, each kept consistent with what `full_read_apply` writes on a re-apply:
  - each record whose history holds a "2026-11-21 (Sprint 15 Task H, ...)" note gets a dated note carrying
    FORMAT_ONLY_MARK that names the real prompt; the old note stays, as an amendment does, and the full read keeps
    its ownership of the record (`store.ingest.last_change`);
  - each first-pass read row the apply wrote under Sprint 15's reader is corrected in place to Sprint 18's reader,
    with a detail that ends in the correction (`full_read_apply.read_detail`), so a re-apply finds it and adds no
    second row;
  - each of the 28 signed review files names Sprint 18's tag and reader, the old ones kept under "corrected".

DRY RUN BY DEFAULT; `--apply` takes a verified backup first, writes the store, then the review files. Idempotent: a
second apply finds nothing.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from store import connect, script_paths  # noqa: E402
from store.backup import backup_before_write  # noqa: E402
from store.ingest import FORMAT_ONLY_MARK, append_updated_reason  # noqa: E402

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


review = _load("f117_review", "f117_review.py")
apply = _load("full_read_apply", "full_read_apply.py")

_, DB_PATH, _ = script_paths(__file__)
TODAY = "2026-11-30"
DECIDED = "Sprint 19 q10"
APPLIED_ON = "2026-11-21"
WRONG = f"{APPLIED_ON} ({review.S15_TAG})"
NOTE = (f"{TODAY} ({DECIDED}): {FORMAT_ONLY_MARK} the {APPLIED_ON} note names {review.S15_TAG} and "
        f"manifests/sprint15_f114_reads/READER_PROMPT.md; the read ran under "
        f"manifests/sprint18_f114_reads/READER_PROMPT.md, as {review.S18_TAG}. No field changed; INTAKE_WORKFLOW.md "
        "section 82")
CORRECTED = {"on": TODAY, "decided": DECIDED, "was_tag": review.S15_TAG, "was_reader": review.S15_READER}


def corrected_reviews() -> dict[str, dict]:
    """Each of the 28 review files, as corrected; one already corrected is returned as it is."""
    out = {}
    for g in review.S18_GROUPS:
        r = json.loads((apply.REVIEWS_DIR / f"{g}.json").read_text(encoding="utf-8"))
        if r["reviewed_on"] != APPLIED_ON:
            raise ValueError(f"{g}: reviewed {r['reviewed_on']}, not {APPLIED_ON}; not one of Sprint 18's")
        if "corrected" not in r:
            if (r["tag"], r["reader"]) != (review.S15_TAG, review.S15_READER) or r.get("tags") or r.get("readers"):
                raise ValueError(f"{g}: its review does not name Sprint 15's tag and reader alone; correct it by hand")
            r = {**r, "tag": review.S18_TAG, "reader": review.S18_READER, "corrected": CORRECTED}
        out[g] = r
    return out


def notes_due(conn) -> list[str]:
    """The records whose history holds the wrong note and not yet the correction."""
    return [r[0] for r in conn.execute(
        "SELECT id FROM records WHERE instr(updated_reason, ?) > 0 AND instr(updated_reason, ?) = 0 ORDER BY id",
        (WRONG, f"({DECIDED}): {FORMAT_ONLY_MARK}"))]


def reads_due(conn, fixed: dict[str, dict]) -> list[tuple[str, str, str, str]]:
    """(record id, old detail, new reader, new detail) for each first-pass read row written under Sprint 15's reader
    on the apply day, the new ones as full_read_apply writes them from the corrected reviews."""
    for g, r in fixed.items():  # the applier's tables as the corrected files fill them
        apply.GROUP_TAG[g], apply.GROUP_READER[g] = r["tag"], r["reader"]
        apply.CORRECTED[g] = apply.corrected_note(r["corrected"])
    out = []
    for g, p in apply.load_groups():
        if g not in fixed:
            continue
        rid = p["record_id"]
        rows = [row[0] for row in conn.execute(
            "SELECT detail FROM paper_reads WHERE record_id = ? AND reader = ? AND read_on = ?",
            (rid, review.S15_READER, APPLIED_ON)) if f", group {g})" in row[0]]
        if len(rows) > 1:
            raise ValueError(f"{rid}: {len(rows)} first-pass rows under Sprint 15's reader for {g}")
        if rows:
            out.append((rid, rows[0], apply.reader(g, rid), apply.read_detail(g, p)))
    return out


def apply_changes(conn, fixed: dict[str, dict]) -> list[str]:
    log = []
    for rid in notes_due(conn):
        append_updated_reason(conn, rid, NOTE, TODAY)
        log.append(f"note {rid}")
    for rid, old, name, detail in reads_due(conn, fixed):
        conn.execute("UPDATE paper_reads SET reader = ?, detail = ? WHERE record_id = ? AND reader = ? AND "
                     "read_on = ? AND detail = ?", (name, detail, rid, review.S15_READER, APPLIED_ON, old))
        log.append(f"read {rid}")
    return log


def write_reviews(fixed: dict[str, dict]) -> int:
    n = 0
    for g, r in fixed.items():
        path = apply.REVIEWS_DIR / f"{g}.json"
        text = json.dumps(r, indent=1, ensure_ascii=False) + "\n"
        if path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
            n += 1
    return n


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    fixed = corrected_reviews()
    conn = connect(DB_PATH)
    if "--apply" not in args:
        try:
            notes, reads = notes_due(conn), reads_due(conn, fixed)
        finally:
            conn.close()
        todo = sum(1 for g in fixed if "corrected" not in json.loads(
            (apply.REVIEWS_DIR / f"{g}.json").read_text(encoding="utf-8")))
        print(f"{len(notes)} record notes, {len(reads)} read rows, {todo} review files. "
              "DRY RUN: nothing written. Re-run with --apply.")
        return 0
    conn.close()
    backup_before_write(DB_PATH, "Sprint 19 q10 Sprint 18 reader prompt correction")
    conn = connect(DB_PATH)
    conn.execute("PRAGMA busy_timeout = 120000")
    try:
        log = apply_changes(conn, fixed)
        conn.commit()
    finally:
        conn.close()
    files = write_reviews(fixed)  # after the store, so a failed write leaves the files naming what the store holds
    print(f"{sum(x.startswith('note ') for x in log)} record notes, {sum(x.startswith('read ') for x in log)} read "
          f"rows, {files} review files")
    print("APPLIED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
