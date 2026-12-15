"""Part groups (Sprint 19 Task D, INTAKE_WORKFLOW.md section 82): one paper of a multi-paper ledger group, read on its
own under a brief named `<g>-rN`.

That name is also a re-entry's (F125: `<g>-rN` reads what `<g>`'s review left unread), and the review and apply
scripts took every `-rN` name as one: they required `<g>` to have a review and took the records from it. Nobody read
g160 or g161, so 22 of Sprint 19's 60 briefs could not be finalized. A part is told from a re-entry by explicit data,
never by its parent's having no review (that would flip the day the parent is reviewed): the committed reading
rankings, whose `selected` entries name each brief with its ledger group and record.

`parts()` is the one source for both `f117_build_groups.reentry_briefs` and `full_read_apply.group_records`, so the
two cannot take a part's records from different places."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "manifests" / "sprint13_g_ledger.json"
# Every ranking that selected single papers out of ledger groups; a later sprint's ranking is added here.
RANKINGS = (ROOT / "manifests" / "sprint19_reading_ranking.json",
            ROOT / "manifests" / "sprint20_reading_selection.json",
            ROOT / "manifests" / "sprint21_reading_selection.json")


def second_reads(rankings=RANKINGS) -> set[str]:
    """The part briefs that read again a paper its group already read and applied (Sprint 20 Task A: the QCi pages,
    INTAKE_WORKFLOW.md section 86). Each is marked `second_read_of` in its ranking. Its parent's read came first and
    stays as it was applied, so `parts_of` never takes such a part's record out of the parent."""
    return set(second_read_parents(rankings))


def second_read_parents(rankings=RANKINGS) -> dict[str, str]:
    """second-read brief -> the group whose read it reads again (its `second_read_of`)."""
    return {x["brief"]: x["second_read_of"] for path in rankings
            for x in json.loads(Path(path).read_text(encoding="utf-8"))["selected"] if x.get("second_read_of")}


def parts(rankings=RANKINGS, ledger: Path = LEDGER) -> dict[str, tuple[str, list[str]]]:
    """part brief -> (its ledger group, its records). Refused: a part whose record is not in its group's ledger
    records, two parts that share a record, and one brief named for two groups."""
    groups = json.loads(Path(ledger).read_text(encoding="utf-8"))["groups"]
    out: dict[str, tuple[str, list[str]]] = {}
    owner: dict[str, str] = {}
    for path in rankings:
        for x in json.loads(Path(path).read_text(encoding="utf-8"))["selected"]:
            brief, g, rid = x["brief"], x["group"], x["record_id"]
            if brief == g:
                continue  # a one-paper group read whole: an ordinary group, not a part
            if rid not in {r["record_id"] for r in groups[g]["records"]}:
                raise ValueError(f"part {brief}: {rid} is not a record of ledger group {g}")
            if rid in owner and owner[rid] != brief:
                raise ValueError(f"part {brief}: {rid} is already read by part {owner[rid]}")
            if brief in out and out[brief][0] != g:
                raise ValueError(f"part {brief}: named for groups {out[brief][0]} and {g}")
            owner[rid] = brief
            out.setdefault(brief, (g, []))[1].append(rid)
    return out


def parts_of(g: str, table: dict[str, tuple[str, list[str]]] | None = None,
             second: set[str] | None = None) -> set[str]:
    """The records a ledger group's parts have already read: a later whole read of `g` leaves them out. A second
    read (`second_reads`) came after its parent's read, so it takes nothing out of the parent."""
    table = parts() if table is None else table
    second = second_reads() if second is None else second
    return {r for brief, (parent, rids) in table.items() if parent == g and brief not in second for r in rids}
