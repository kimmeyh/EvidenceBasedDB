"""Ingestion helpers for paper and assertion records (Sprint 1 Task E/F).

ADR-0005 section 2b2: a paper is a source of assertions, not a record in
itself. Ingesting a paper means writing one paper record plus one or more
assertion records it yields, linked through paper_yields. This module is
the reusable path Task E proves out on one paper and Task F runs 46 times.
"""
from __future__ import annotations

import re
import sqlite3
from dataclasses import dataclass, field, fields, replace
from pathlib import Path

from store import citations
from store.common_names import with_common_names
from store.quotes import Verified

HAND_MARKER = "hand-transcribed from"
# In the note of every Task G sync, so sync_assertion knows a row was re-read in full (Sprint 13 Task G, F113).
FULL_READ_MARK = "re-read in full (Sprint 13 Task G, F113)"
# In the note of a change to a record's format, never its words (Sprint 14 retrospective Q7, INTAKE_WORKFLOW.md
# section 59): last_change skips it, so it never takes a full read's ownership of a record away.
FORMAT_ONLY_MARK = "format only:"
NOT_YET_SCREENED = "; not yet screened"  # bulk-intake disposition suffix; set_tier removes it on promotion
MIN_VISIBLE_WORDS = 50  # below this a saved web page is a shell, not the content (Sprint 5 Task B)

# ADR-0004 A6 and ADR-0005 A4 (2026-10-03, Sprint 6 Task E). The schema
# CHECKs hold the same sets; the door holds them too so a refusal can say
# what to do instead.
DERIVATIONS = ("extracted", "synthesized", "project")
CLAIM_TYPES = ("positive", "absence", "vendor-self-claim")
READ_EXTENTS = ("full", "partial", "abstract", "html-render", "summary", "grep", "subagent")
READ_QUALIFYING = ("full", "partial")  # what `read` needs (ADR-0005 A4 (c))
PROBE_FIELDS = ("publication_status", "version_of", "access_status", "affiliations")
PUBLICATION_STATUSES = ("published", "preprint", "withdrawn", "retracted")
LINK_TYPES = ("code-of", "dataset-of", "version-of", "superseded-by", "responds-to", "cites")  # cites: ADR-0005 A10
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def visible_words(data: bytes) -> int:
    """Words a reader would see in a saved HTML page: scripts and styles
    removed, then tags. The one implementation; the Sprint 5 download
    scripts import it from here."""
    text = data.decode("utf-8", errors="replace")
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", text, flags=re.S | re.I)
    return len(re.sub(r"<[^>]+>", " ", text).split())


class _DerivedByDoor:
    """The mark `derive_citation` puts on a citation IT fetched.

    A sentinel OBJECT, not a string, so a caller cannot write the value by
    hand. `validate_paper` accepts a caller-supplied api-origin citation
    only when it carries this exact object (compared by identity) or the
    caller declares REPLAY out loud.

    PR #30 round-2 review, 2026-09-23: the previous marker was the string
    "api", which any caller could type, so the rule refused an OMISSION but
    not a FABRICATION -- a fabricated citation on a resolvable id was
    accepted with no network call by changing one string literal to the
    value that reads as more legitimate. A marker the caller can forge is
    not a marker.
    """

    __slots__ = ()

    def __repr__(self) -> str:  # pragma: no cover -- diagnostics only
        return "<derived by the door from the source of record>"


DERIVED_BY_DOOR = _DerivedByDoor()
REPLAY = "replay"  # the caller's declared exception: a fixture, a historical one-off

# Audit trail belongs in updated_reason/evidence, never inside a citation
# string (F10 review: loke's 700-character correction narrative, the
# kordzanganeh arXiv-id note, two duplicate-file notes all lived in
# `citation`, which is why the field could not be machine-validated).
_AUDIT_MARKERS = ("CORRECTED", "NOTE:", "verified against", "recorded once", "identically-content")
_TIER_IN_TEXT = re.compile(
    r"\b(seen|screened|read)[- ]tier\b"                       # "seen tier", "read-tier"
    r"|\btier\s*[:=]?\s*'?(seen|screened|read)\b"              # "tier: screened"
    r"|\b(seen|screened|read)(/(seen|screened|read))?[- ]candidate\b",  # "screened/read candidate"
    re.IGNORECASE,
)
_ACCESS_URL_SEP = " | "  # hand-origin access: "<existing local path> | <https URL>"
_ANCHOR = re.compile(r"\s--\s\S")


@dataclass
class PaperRecord:
    """One paper as it enters the store.

    Sprint 4 Task B (F25 C1-C3) changed the contract: `citation` is no
    longer a free-text input. Declare `citation_origin`:

    - "api": `access` carries an arXiv id or DOI; leave `citation` None and
      `insert_paper()` derives the citation AND the title (`value`) from
      the source of record via store.citations.

      A pre-rendered citation may be supplied ONLY with
      `citation_source=REPLAY` naming why (a fixture, a historical one-off
      whose API response is not being re-fetched); what the door itself
      derived carries DERIVED_BY_DOOR, a sentinel a caller cannot write.
      PR #30 review, 2026-09-22: until then any api-origin record could
      carry an arbitrary citation and title with no network call and no
      complaint, which reinstates the exact defect class the door exists
      to stop -- a fabricated citation on a paper whose id would have
      given the true one.

      SCOPE, stated because the first version of this docstring overclaimed
      (round-2 review, 2026-09-23): `citation_source` lives on this
      dataclass only. It is NOT a column and NOT in the export, so a replay
      is visible in the CALLING SCRIPT's source, not in the shipped
      artifact. Persisting it is recorded as a Sprint 5 decision in
      docs/INTAKE_WORKFLOW.md.
    - "hand": `access` carries NO resolvable id (a vendor PDF, a report).
      Then `hand_transcribed_from` names where the eye read it ("cover",
      "p.1 byline"), `citation` must say so visibly (HAND_MARKER), and
      `access` must be an existing local path -- never the bare words
      "local file".

    `value` is the paper's TITLE (ADR-0004 section 3: value is "what it
    is"); it used to be a third copy of the citation string.
    """
    id: str
    tier: str  # 'seen' | 'screened' | 'read'
    access: str
    disposition: str
    context: str  # primary context id, also inserted into record_contexts
    value: str = ""  # title; filled from the resolver when citation_origin == "api"
    citation: str | None = None
    citation_origin: str = ""  # "api" | "hand" -- must be declared explicitly
    # How an api-origin record came to carry a rendered citation. The only
    # two accepted values are DERIVED_BY_DOOR -- a sentinel object that only
    # derive_citation can attach, so a caller cannot type it -- and the
    # literal REPLAY, the caller declaring a deliberate exception. Anything
    # else, including the default, means a caller supplied a citation it
    # should not have. See the class docstring and _DerivedByDoor.
    citation_source: object = ""
    hand_transcribed_from: str | None = None
    evidence_tag: str = "N/A"
    evidence: str | None = None
    mined_by: str | None = None
    checked_against_source: str | None = None
    updated: str = ""
    updated_reason: str = ""
    applicability: list[tuple[str, str]] = field(default_factory=list)  # (context_id, rationale)
    # ADR-0005 A4 (Sprint 6 Task E). `metadata_provider` is set by the door
    # from the registry that answered; a caller supplies it only on replay.
    metadata_provider: str | None = None
    coi: str | None = None  # a DISCLOSED conflict of interest, ending in its anchor
    found_via: list[tuple[str, str | None]] = field(default_factory=list)  # (route, cited_as)
    reads: list[tuple[str, str, str, str]] = field(default_factory=list)  # (reader, read_on, extent, detail)


@dataclass
class AssertionRecord:
    id: str
    value: str
    provenance: str
    evidence_tag: str
    context: str
    citation_context: str | None = None
    units: str | None = None
    rounding: str | None = None
    documents: list[str] = field(default_factory=list)
    certainty: str | None = None
    certainty_reasons: str | None = None
    fidelity: str | None = None
    reading_level: int | None = None
    supports: list[str] = field(default_factory=list)
    contradicts: list[str] = field(default_factory=list)
    updated: str = ""
    updated_reason: str = ""
    # ADR-0004 A6 (Sprint 6 Task E). `derivation` has no default on
    # purpose: whether a claim was read from a source, synthesized from
    # other assertions, or is a fact about this project is the caller's
    # statement to make, never the door's guess.
    derivation: str = ""
    claim_type: str = "positive"
    search_scope: str | None = None


def last_change(updated_reason: str | None) -> str:
    """The last note in a record's history that is not a format-only one (FORMAT_ONLY_MARK); "" when none."""
    for note in reversed((updated_reason or "").split(" | ")):
        if FORMAT_ONLY_MARK not in note:
            return note
    return ""


# The note a team-lead decision writes, in either of two shapes: the decision in the header, e.g. "2026-11-05
# (Sprint 15 Manual Validation, Q6 = 2): ...", or named in the body, e.g. "2026-10-13 (Sprint 8 Task C, F65 and
# F63): certainty UPGRADED ... the team lead's decision at Sprint 8 Manual Validation (Q7)" (fresh-eyes review,
# 2026-11-05). A new decision note uses one of these shapes, or decided_day does not see it.
_DECISION_NOTE = re.compile(r"(\d{4}-\d{2}-\d{2}) \(Sprint \d+ Manual Validation\b")
_DECISION_BODY = re.compile(r"the team lead's decision at Sprint \d+ Manual Validation\b")


# The note a coordinator requote writes (Sprint 19 F152, Sprint 20 F157): quotes added from the paper that hold the
# value. A sync dated before it is a re-apply of older work and would put the older quotes back (Sprint 20 gate: 7
# one-time appliers of Sprints 9 to 13 would have undone F157's requotes on the rows they entered).
REQUOTE_MARK = "quotes added that hold the value"


def requote_day(updated_reason: str | None) -> str:
    """The day of the latest requote note (REQUOTE_MARK) in a record's history; "" when none."""
    return max((n[:10] for n in (updated_reason or "").split(" | ") if REQUOTE_MARK in n and _DATE.match(n[:10])),
               default="")


def decided_day(updated_reason: str | None) -> str:
    """The day of the latest Manual Validation decision note in a record's history; "" when none."""
    days = []
    for n in (updated_reason or "").split(" | "):
        if (m := _DECISION_NOTE.match(n)):
            days.append(m.group(1))
        elif _DATE.match(n[:10]) and _DECISION_BODY.search(n):
            days.append(n[:10])
    return max(days, default="")


def append_updated_reason(conn, record_id: str, note: str, today: str) -> str:
    """Append `note` to a record's `updated_reason`. NEVER replace it.

    `updated_reason` is the row's own account of why it says what it says.
    ADR-0004 section 2 makes `export/` the artifact the whole review
    mechanism depends on, and CLAUDE.md: "A record that cannot say where its
    value came from is the defect this whole system exists against."

    WHY THIS FUNCTION EXISTS RATHER THAN A LINE IN EACH SCRIPT. Sprint 4's
    correction passes each spelled the join themselves, and three of them
    spelled it with an inverted ternary that kept the prior text only when
    the row had been touched the SAME DAY. That ran: prior `updated_reason`
    survived on 0 of 44 paper records; 43 lost "Sprint 1 Task F: 46-paper
    seed set loaded at seen tier". A guard that scanned the scripts' SOURCE
    for the bad phrasing was then defeated by three rewrites that destroy
    history while keeping the shape (PR #30 round-2 audit, 2026-09-23).

    One implementation, executed by
    tests/test_updated_reason_is_append_only.py against a real row, is the
    only form that guards the BEHAVIOR. Callers must not re-implement the
    join; the test asserts they do not.

    Returns the new value, for logging.
    """
    row = conn.execute("SELECT updated_reason FROM records WHERE id = ?", (record_id,)).fetchone()
    if row is None:
        raise ValueError(f"record {record_id!r} does not exist")
    existing = (row[0] or "").strip()
    joined = f"{existing} | {note}" if existing else note
    conn.execute("UPDATE records SET updated = ?, updated_reason = ? WHERE id = ?",
                 (today, joined, record_id))
    return joined


def admission_upgrade_reason(prior: str, cost: str, decision: str = "") -> str:
    """The `certainty_reasons` for a one-level upgrade for admission against
    interest: the prior reasons, then the upgrade, then what the claim cost
    its author ("costly to disclose, because <cost>"), as ADR-0005 A4 (e)
    and the F47 test require.

    One implementation, like `append_updated_reason` (Sprint 8
    retrospective I3): Sprint 8's first Q7 apply spelled the reason in its
    own script and left the cost out; the F47 test caught it after the
    write, and the store was restored from its backup. A caller that builds
    the reason here cannot leave the cost out. `decision` names who
    approved the upgrade and when, where that is not the reading itself.
    """
    cost = cost.strip()
    if not cost:
        raise ValueError("an admission-against-interest upgrade must say what the claim cost its author")
    by = f", {decision}" if decision else ""
    return f"{prior.rstrip().rstrip('.')}. UPGRADED one level for admission against interest{by}: costly to disclose, because {cost}"


def validate_paper(paper: PaperRecord, check_local_paths: bool = True) -> None:
    """Enforce ADR-0005 section 2's rule that checked_against_source is
    set at tier 'read'. Fixed 2026-09-18 (F6 finding 2, PR #1 review):
    schema.sql's comment promised an application-layer check that did not
    exist -- insert_paper() accepted any tier/checked_against_source
    combination unchecked.

    Why here and not in the schema: the rule IS expressible as a table-
    level CHECK in SQLite (`CHECK (tier != 'read' OR checked_against_source
    IS NOT NULL)` -- corrected 2026-09-19, Copilot PR #20 review; an earlier
    version of this docstring and of schema.sql's comment wrongly said a
    trigger was needed). Since Sprint 4 Task B (2026-09-19) the CHECK is in
    schema.sql and was applied to the live store by
    scripts/migrate_paper_fields_drop_citation.py. This application-layer
    check stays as well because a CHECK cannot reject a blank string or
    explain what to do instead; belt and braces is correct for the field
    ADR-0005 calls the read-tier gate.

    'never' is a valid, meaningful value (a statement someone made) and
    satisfies this check. None AND blank/whitespace-only both fail it
    (Copilot PR #20 review, 2026-09-19: an empty string previously passed,
    letting the required field be effectively missing).

    `check_local_paths=False` skips ONE rule: that a hand-origin record's
    local file exists on THIS machine. Every other rule still runs. It is
    a property of the machine, not of the record, and exists for
    store/rebuild.py (Sprint 5 Task A, F30): rebuilding the store from the
    committed export must work on a CI runner that has no
    D:/Data/Harold/EvidenceBasedDB. Intake never passes it.
    """
    value = paper.checked_against_source
    if paper.tier == "read" and (value is None or not value.strip()):
        raise ValueError(
            f"paper {paper.id!r} is tier='read' but checked_against_source is "
            f"{'not set' if value is None else 'blank'}. ADR-0005 section 2 requires "
            "it at this tier -- use the literal string 'never' if that is genuinely "
            "the intended value, not None or an empty string."
        )

    # --- Sprint 4 Task B (F25 C1/C2): the door's rules. Each has a failing test. ---
    pid = paper.id
    resolvable = citations.parse_access(paper.access)
    if paper.citation_origin not in ("api", "hand"):
        raise ValueError(
            f"paper {pid!r}: citation_origin must be declared as 'api' or 'hand' "
            f"(got {paper.citation_origin!r}). ADR-0005 section 2: citations are pulled "
            "from an API, never hand-typed; a hand transcription is the explicit exception."
        )
    if paper.citation_origin == "api" and resolvable is None:
        raise ValueError(
            f"paper {pid!r}: citation_origin='api' but access {paper.access!r} carries no "
            "arXiv id or DOI. Give a resolvable id, or declare citation_origin='hand' with "
            "hand_transcribed_from and a real local path."
        )
    if paper.citation_origin == "hand":
        if resolvable is not None:
            raise ValueError(
                f"paper {pid!r}: access {paper.access!r} carries a resolvable id "
                f"({resolvable[0]} {resolvable[1]}); hand-typing a citation for it is exactly "
                "the defect F10 found four times. Use citation_origin='api'."
            )
        if not (paper.hand_transcribed_from or "").strip():
            raise ValueError(f"paper {pid!r}: citation_origin='hand' requires hand_transcribed_from (e.g. 'cover', 'p.1 byline').")
        if not paper.citation or HAND_MARKER not in paper.citation:
            raise ValueError(
                f"paper {pid!r}: a hand-transcribed citation must say so visibly -- include "
                f"'{HAND_MARKER} <page>' in the citation string."
            )
        # "<path> | <url>" keeps a resolvable-but-id-less page (PMLR, an
        # institutional repository) beside the file; the path comes first
        # and must exist. A URL that carried a DOI or arXiv id would have
        # been caught by the resolvable-id rule above.
        local = paper.access.split(_ACCESS_URL_SEP, 1)[0]
        if check_local_paths and not Path(local).exists():
            raise ValueError(
                f"paper {pid!r}: access {paper.access!r} is not an existing local path. "
                "ADR-0005 section 3: access is a DOI, an arXiv id, or a local path outside "
                "version control -- never the bare words 'local file'. An id-less web page "
                f"may follow the path as '<path>{_ACCESS_URL_SEP}<url>'."
            )
        # Sprint 5 retrospective improvement 4 (2026-09-25): the local copy a
        # hand-origin record depends on must carry content. Sprint 5 Task B
        # first saved four publisher bot-challenge pages, a JavaScript shell
        # and a redirect stub as "copies"; the check lived only in the
        # download script. It lives at the door now, so no route can admit
        # a hollow page. Saved web pages (.html/.htm) only; a PDF or a text
        # file cannot be word-counted this way.
        if check_local_paths and Path(local).suffix.lower() in (".html", ".htm"):
            words = visible_words(Path(local).read_bytes())
            if words < MIN_VISIBLE_WORDS:
                raise ValueError(
                    f"paper {pid!r}: the saved page {local!r} has {words} visible words, fewer than "
                    f"{MIN_VISIBLE_WORDS}: a bot challenge, a JavaScript-only shell or a redirect stub, "
                    "not the content. Save the real page (print to PDF, or the text) and point access at it.")
    # A marker counts only as a word of its own: "error-corrected" in a title is not one (Babbush et al. 2021,
    # Sprint 15 Task J), and neither is "Corrected-error" or "Correctedness" (Copilot's review of PR #149: the
    # right side is guarded too). The right guard applies only to a marker that ends in a letter, and refuses a
    # hyphen only before a letter, so "NOTE:x" and "CORRECTED-2026-09-16" are still refused (fresh-eyes review).
    audit = [m for m in _AUDIT_MARKERS if paper.citation and re.search(
        rf"(?<![\w-]){re.escape(m)}{r'(?!\w|-[A-Za-z])' if m[-1].isalnum() else ''}", paper.citation, re.I)]
    if audit:
        raise ValueError(
            f"paper {pid!r}: citation carries audit-trail text ({', '.join(audit)}). "
            "Corrections and notes belong in updated_reason or evidence, not in the citation."
        )
    # An api-origin record must let the door derive its citation, unless it
    # explicitly declares itself a replay. Without this, a fabricated
    # citation and title on a resolvable id passed unchallenged and without
    # a network call -- the dupont/kordzanganeh defect class, reinstated
    # (PR #30 review, 2026-09-22).
    if (paper.citation_origin == "api" and paper.citation is not None
            and paper.citation_source is not DERIVED_BY_DOOR
            and paper.citation_source != REPLAY):
        raise ValueError(
            f"paper {pid!r}: citation_origin='api' with a citation supplied by the caller. Leave "
            "citation=None and the door derives it from the source of record. If this is a fixture "
            "or a historical one-off whose API response is deliberately not re-fetched, declare "
            "citation_source=REPLAY so the exception is visible in the record and in the diff. The "
            "door's own marker is a sentinel object a caller cannot write."
        )
    # The title is the record's value. An api-origin paper whose citation is
    # still None gets both from the API in derive_citation(); every other
    # shape must arrive with the title already filled in.
    to_be_derived = paper.citation_origin == "api" and paper.citation is None
    if not to_be_derived and not (paper.value or "").strip():
        raise ValueError(
            f"paper {pid!r}: value (the title) is empty. A paper record's value is its title; "
            "for citation_origin='api' leave citation=None and the door fills both from the API."
        )
    if "\n" in paper.disposition or "\r" in paper.disposition:
        raise ValueError(f"paper {pid!r}: disposition must be one line (ADR-0005 section 2).")
    if _TIER_IN_TEXT.search(paper.disposition):
        raise ValueError(
            f"paper {pid!r}: disposition names a tier; the `tier` column is the resolver "
            "and a second copy in prose is the drift this store exists against."
        )
    for context_id, rationale in paper.applicability:
        if not _ANCHOR.search(rationale or ""):
            raise ValueError(
                f"paper {pid!r}: applicability rationale for {context_id!r} has no source anchor. "
                "End it with ' -- <where you read it>' (e.g. ' -- p.1 keywords', "
                "' -- arXiv affiliation block'); a rationale that cannot say where its value "
                "came from is the defect this whole system exists against."
            )
    # --- ADR-0005 A4 (Sprint 6 Task E): the stored reference fields. ---
    if paper.coi is not None and not _ANCHOR.search(paper.coi):
        raise ValueError(
            f"paper {pid!r}: coi records a DISCLOSED interest and must end with its anchor "
            "(' -- p.12 competing interests'). Affiliations are computed, not typed here.")
    for route, _cited_as in paper.found_via:
        if not (route or "").strip():
            raise ValueError(f"paper {pid!r}: a found_via route is blank; name the collection and locator.")
    for read in paper.reads:
        validate_read(pid, *read)
    # The read gate holds at insert as well as at promotion (fresh-eyes
    # review, 2026-10-03: `intake --tier read` went around set_tier). The
    # 12 records at `read` before A4 were back-filled by Task F first.
    if paper.tier == "read":
        qualifying_read_problem(pid, paper.reads, paper.checked_against_source)
    # A provider is the door's statement about which registry answered, so a
    # caller may carry one only for a citation the door derived or a replay.
    if paper.metadata_provider is not None and paper.citation_source is not DERIVED_BY_DOOR \
            and paper.citation_source != REPLAY:
        raise ValueError(
            f"paper {pid!r}: metadata_provider is set by the door from the registry that answered; "
            "a caller supplies it only with citation_source=REPLAY.")


def qualifying_read_problem(record_id: str, reads, checked_against_source: str | None) -> None:
    """ADR-0005 A4 (c): `read` needs a 'full' or 'partial' row by the reader
    who sets `checked_against_source` (named in it). `reads` is a list of
    (reader, read_on, extent, detail). Raises with what was found."""
    extents = sorted({r[2] for r in reads})
    cas = checked_against_source or ""
    if not any(r[2] in READ_QUALIFYING and r[0] in cas for r in reads):
        raise ValueError(
            f"cannot set paper {record_id!r} to tier='read': its read_extent is {extents or 'not recorded'}"
            f"{' (no qualifying row by a reader named in checked_against_source)' if extents else ''}. "
            "ADR-0005 A4: `read` needs a 'full' or 'partial' read by the reader who checks it; grep, "
            "subagent, summary, abstract and html-render alone do not qualify. Record the pages read "
            "with add_read first.")


def validate_read(record_id: str, reader: str, read_on: str, extent: str, detail: str = "") -> None:
    """One `read_extent` row (ADR-0005 A4 (c))."""
    if extent not in READ_EXTENTS:
        raise ValueError(f"paper {record_id!r}: read extent {extent!r} is not one of {READ_EXTENTS}.")
    if not (reader or "").strip():
        raise ValueError(f"paper {record_id!r}: a read row needs its reader.")
    if not _DATE.match(read_on or ""):
        raise ValueError(f"paper {record_id!r}: read_on {read_on!r} must be YYYY-MM-DD.")
    if extent == "partial" and not (detail or "").strip():
        raise ValueError(f"paper {record_id!r}: a 'partial' read must say what was read (pages, sections).")


def validate_assertion(assertion: AssertionRecord) -> None:
    """ADR-0004 A6: what the door can check on the record itself. The
    synthesized-inputs rule (at least two `supports`) cannot be checked
    here: the rebuild writes every relation after every assertion exists.
    It is store.resolvers.synthesis_input_problems, run by a test over the
    committed export."""
    aid = assertion.id
    if assertion.derivation not in DERIVATIONS:
        raise ValueError(
            f"assertion {aid!r}: derivation must be one of {DERIVATIONS} (got {assertion.derivation!r}). "
            "ADR-0004 A6: say whether a source yields it, it synthesizes other assertions, or it is "
            "a fact about this project.")
    if assertion.claim_type not in CLAIM_TYPES:
        raise ValueError(f"assertion {aid!r}: claim_type must be one of {CLAIM_TYPES} (got {assertion.claim_type!r}).")
    if assertion.claim_type == "absence" and not (assertion.search_scope or "").strip():
        raise ValueError(
            f"assertion {aid!r}: an absence claim is only as good as the search behind it. "
            "Set search_scope to what was searched and the date.")


def set_tier(
    conn: sqlite3.Connection,
    record_id: str,
    tier: str,
    checked_against_source: str | None = None,
) -> None:
    """The ONLY sanctioned way to change a paper's tier after insert.

    PR #20 review (2026-09-19): validate_paper() ran on insert only, and the
    one other tier writer in the repository (ingest_seed_set.py's promotion
    UPDATE) bypassed it entirely. Harmless today because that UPDATE only
    ever sets 'screened', but the next promotion to 'read' would have
    reintroduced exactly the gap F6 finding 2 closed, with no test to catch
    it. Route every tier change through here so the read-tier rule holds
    at the column, not at one call site; the schema-level CHECK lands with
    F25 B4's table rebuild.

    If `checked_against_source` is given it is written alongside the tier;
    otherwise the row's existing value is what the rule is checked against.
    """
    row = conn.execute(
        "SELECT checked_against_source FROM paper_fields WHERE record_id = ?", (record_id,)
    ).fetchone()
    if row is None:
        raise ValueError(f"paper {record_id!r} has no paper_fields row")
    # A promotion owes every lower tier's obligations too (Sprint 5
    # retrospective improvement 1, 2026-09-25). ADR-0005 Amendment A2 makes
    # applicability `screened`'s obligation, and `read` includes it; the F28
    # pilot promoted six papers seen -> read with none, and only a suite-wide
    # test caught it afterwards. Refused here, at the one promotion path,
    # beside the read-tier check below that already worked this way.
    if tier in ("screened", "read") and not conn.execute(
            "SELECT 1 FROM paper_applicability WHERE record_id = ? LIMIT 1", (record_id,)).fetchone():
        raise ValueError(
            f"cannot set paper {record_id!r} to tier={tier!r}: it has no applicability. ADR-0005 "
            "Amendment A2: `screened` (and so `read`) requires applicability derived from the source, "
            "each rationale ending in its source anchor. Write the applicability rows first.")
    # ADR-0005 A4 (c), decisions Q3 and Q7: `read` needs a reader who read
    # the source itself, in full or in named part. A grep, a subagent's
    # report, a summary, an abstract or an HTML render alone does not
    # qualify; on 2026-09-28 a grep reported "no source" for a claim page
    # 14 states.
    effective = checked_against_source if checked_against_source is not None else row["checked_against_source"]
    if tier == "read" and (effective is None or not effective.strip()):
        raise ValueError(
            f"cannot set paper {record_id!r} to tier='read': checked_against_source is "
            f"{'not set' if effective is None else 'blank'}. ADR-0005 section 2 requires it "
            "at this tier -- pass checked_against_source (the literal 'never' is valid)."
        )
    if tier == "read":
        reads = [tuple(r) for r in conn.execute(
            "SELECT reader, read_on, extent, detail FROM paper_reads WHERE record_id = ?", (record_id,))]
        qualifying_read_problem(record_id, reads, effective)
    if checked_against_source is not None:
        conn.execute(
            "UPDATE paper_fields SET tier = ?, checked_against_source = ? WHERE record_id = ?",
            (tier, checked_against_source, record_id),
        )
    else:
        conn.execute("UPDATE paper_fields SET tier = ? WHERE record_id = ?", (tier, record_id))
    # Team lead, Sprint 5 Manual Validation Q7 (2026-09-25): bulk `seen`
    # dispositions keep "; not yet screened", and the clause is removed at
    # each promotion. Done HERE, the one sanctioned tier-change path, so no
    # promotion can leave it stale (the F28 pilot did, six times).
    if tier != "seen":
        disp = conn.execute("SELECT disposition FROM paper_fields WHERE record_id = ?", (record_id,)).fetchone()[0]
        if disp.endswith(NOT_YET_SCREENED):
            from datetime import date
            conn.execute("UPDATE paper_fields SET disposition = ? WHERE record_id = ?",
                         (disp[: -len(NOT_YET_SCREENED)], record_id))
            append_updated_reason(conn, record_id, f"{date.today().isoformat()}: promoted to {tier}; "
                                  "removed 'not yet screened' from the disposition", date.today().isoformat())


def derive_citation(paper: PaperRecord, fetcher: citations.Fetcher | None = None) -> PaperRecord:
    """For an api-origin paper with no citation yet: fetch the source of
    record and fill `citation` and `value` (title). Returns a new record;
    the input is not mutated. No-op when a citation is already present."""
    if paper.citation_origin != "api" or paper.citation is not None:
        return paper
    md, rendered = citations.resolve(paper.access, fetcher=fetcher)
    # The sentinel records that the DOOR filled this in, which is what lets
    # validate_paper tell a derived citation from one a caller supplied. An
    # object rather than a string precisely so a caller cannot forge it
    # (PR #30 round-2 review, 2026-09-23).
    return replace(paper, citation=rendered, value=paper.value or md.title,
                   citation_source=DERIVED_BY_DOOR,
                   metadata_provider=paper.metadata_provider or citations.provider_of(md))


def insert_paper(
    conn: sqlite3.Connection,
    paper: PaperRecord,
    fetcher: citations.Fetcher | None = None,
    check_local_paths: bool = True,
) -> PaperRecord:
    """The ONLY way a paper enters the store. Derives the citation from the
    source of record for api-origin papers (unless one was supplied), then
    validates every rule, then writes. Returns the record as written.
    `paper_fields.citation` no longer exists (Sprint 4 Task B, F25 B4/Q2):
    the citation lives once, in records.provenance, and the export reads it
    from there."""
    paper = derive_citation(paper, fetcher)
    validate_paper(paper, check_local_paths=check_local_paths)
    conn.execute(
        "INSERT INTO records (id, class, value, provenance, evidence_tag, updated, updated_reason) "
        "VALUES (?, 'paper', ?, ?, ?, ?, ?)",
        (paper.id, paper.value, paper.citation, paper.evidence_tag, paper.updated, paper.updated_reason),
    )
    conn.execute(
        "INSERT INTO record_contexts (record_id, context_id) VALUES (?, ?)",
        (paper.id, paper.context),
    )
    conn.execute(
        "INSERT INTO paper_fields (record_id, tier, access, disposition, evidence, mined_by, checked_against_source, "
        "metadata_provider, coi) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (paper.id, paper.tier, paper.access, paper.disposition, paper.evidence, paper.mined_by,
         paper.checked_against_source, paper.metadata_provider, paper.coi),
    )
    for route, cited_as in paper.found_via:
        conn.execute("INSERT INTO paper_found_via (record_id, route, cited_as) VALUES (?, ?, ?)",
                     (paper.id, route, cited_as))
    for reader, read_on, extent, detail in paper.reads:
        conn.execute("INSERT INTO paper_reads (record_id, reader, read_on, extent, detail) VALUES (?, ?, ?, ?, ?)",
                     (paper.id, reader, read_on, extent, detail or ""))
    for context_id, rationale in paper.applicability:
        conn.execute(
            "INSERT INTO paper_applicability (record_id, context_id, rationale) VALUES (?, ?, ?)",
            (paper.id, context_id, rationale),
        )
    return paper


def insert_assertion(conn: sqlite3.Connection, assertion: AssertionRecord, yielded_by: str | None = None) -> None:
    assertion = replace(assertion, value=with_common_names(assertion.value))  # Sprint 13 MV Q4
    validate_assertion(assertion)
    conn.execute(
        "INSERT INTO records (id, class, value, provenance, evidence_tag, certainty, certainty_reasons, "
        "fidelity, reading_level, updated, updated_reason) "
        "VALUES (?, 'assertion', ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            assertion.id, assertion.value, assertion.provenance, assertion.evidence_tag,
            assertion.certainty, assertion.certainty_reasons, assertion.fidelity,
            assertion.reading_level, assertion.updated, assertion.updated_reason,
        ),
    )
    conn.execute(
        "INSERT INTO record_contexts (record_id, context_id) VALUES (?, ?)",
        (assertion.id, assertion.context),
    )
    # assertion_fields is written for EVERY assertion since ADR-0004 A6
    # (Sprint 6 Task E): `derivation` and `claim_type` are required. Until
    # then the row was written only when units/rounding/citation_context
    # was set (2026-09-16, Copilot PR #1 review); those three stay NULL
    # when unset and the export still omits them.
    conn.execute(
        "INSERT INTO assertion_fields (record_id, units, rounding, citation_context, derivation, claim_type, "
        "search_scope) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (assertion.id, assertion.units, assertion.rounding, assertion.citation_context,
         assertion.derivation, assertion.claim_type, assertion.search_scope),
    )
    for document in assertion.documents:
        conn.execute(
            "INSERT INTO assertion_documents (record_id, document) VALUES (?, ?)",
            (assertion.id, document),
        )
    if yielded_by is not None:
        conn.execute(
            "INSERT INTO paper_yields (paper_id, assertion_id) VALUES (?, ?)",
            (yielded_by, assertion.id),
        )
    for target in assertion.supports:
        conn.execute(
            "INSERT INTO assertion_relations (from_assertion_id, to_assertion_id, relation) VALUES (?, ?, 'supports')",
            (assertion.id, target),
        )
    for target in assertion.contradicts:
        conn.execute(
            "INSERT INTO assertion_relations (from_assertion_id, to_assertion_id, relation) VALUES (?, ?, 'contradicts')",
            (assertion.id, target),
        )


# Where each AssertionRecord field is stored, for sync_assertion. Every field
# of the dataclass must appear in exactly one group; a new field that does not
# is refused at the first sync, so it cannot be skipped silently.
_SYNC_RECORD_COLUMNS = ("value", "provenance", "evidence_tag", "certainty", "certainty_reasons", "fidelity",
                        "reading_level")
_SYNC_FIELD_COLUMNS = ("units", "rounding", "citation_context", "derivation", "claim_type", "search_scope")
_SYNC_RELATIONS = ("supports", "contradicts")
_SYNC_NOT_COMPARED = ("id", "updated", "updated_reason")  # the key, and the history this function appends to


def _sync_groups_cover_every_field() -> None:
    grouped = (_SYNC_RECORD_COLUMNS + _SYNC_FIELD_COLUMNS + _SYNC_RELATIONS + _SYNC_NOT_COMPARED
               + ("documents", "context"))
    missing = [f.name for f in fields(AssertionRecord) if f.name not in grouped]
    if missing:
        raise TypeError(f"sync_assertion does not know where these AssertionRecord fields are stored: {missing}")


def _require_verified(assertion: AssertionRecord, verified: Verified) -> None:
    if not (isinstance(verified, Verified) and verified.record_id == assertion.id
            and verified.citation_context == assertion.citation_context):
        raise ValueError(f"{assertion.id}: its quotes were not checked against its source "
                         "(store.quotes.require_verbatim) before this write")
    if verified.value != assertion.value:  # Sprint 11 retrospective I1a
        raise ValueError(f"{assertion.id}: its value was not checked against its quotes "
                         "(pass value= to store.quotes.require_verbatim) before this write")


def insert_verified_assertion(conn: sqlite3.Connection, assertion: AssertionRecord, verified: Verified,
                              yielded_by: str | None = None) -> None:
    """`insert_assertion`, refused unless `verified` is what
    `require_verbatim` returned for this record's quotes as written (Sprint
    10 retrospective I2). Scripts from Sprint 11 on write assertions only
    through this and `sync_verified_assertion`
    (tests/test_verified_writes.py)."""
    _require_verified(assertion, verified)
    insert_assertion(conn, assertion, yielded_by=yielded_by)


def checked_when_stored(conn: sqlite3.Connection, assertion: AssertionRecord, source_id: str) -> Verified | None:
    """F136 (Sprint 16 Task A; team lead, 2026-11-05: "The quotes only need to be verified once per PDF, ever"):
    the check of a stored assertion whose quotes and value are exactly what `assertion` would write, and that a
    full read of the same source (`source_id`) already wrote. That write checked those quotes and that value against
    the source (`require_verbatim`), and a sync now writes neither, so they are not checked again.

    None, so the caller checks once before the write, when: the row is new; its quotes or its value (after
    `with_common_names`, as the sync writes it) would change; or no full read of `source_id` wrote it (a row an
    earlier partial read stored, from an abstract or another copy, is checked against the full read's source the
    first time; fresh-eyes review of Task A)."""
    row = conn.execute("SELECT r.value, f.citation_context, r.provenance, r.updated_reason FROM records r "
                       "JOIN assertion_fields f ON f.record_id = r.id WHERE r.id = ? AND r.class = 'assertion'",
                       (assertion.id,)).fetchone()
    if row is None or row[1] != assertion.citation_context or row[0] != with_common_names(assertion.value):
        return None
    if not ((row[2] or "").startswith(f"{source_id}, ") and FULL_READ_MARK in (row[3] or "")):
        return None
    return Verified(assertion.id, assertion.citation_context, assertion.value)


def sync_verified_assertion(conn: sqlite3.Connection, wanted: AssertionRecord, verified: Verified, note: str,
                            today: str) -> list[str]:
    """`sync_assertion`, refused as `insert_verified_assertion` is."""
    _require_verified(wanted, verified)
    return sync_assertion(conn, wanted, note, today)


class UndecidedField(ValueError):
    """A sync would change a stored field that no review decided (F147)."""


def sync_decided_assertion(conn: sqlite3.Connection, wanted: AssertionRecord, verified: Verified, note: str,
                           today: str, decided: set[str]) -> list[str]:
    """F147 (Sprint 18 Task B): `sync_verified_assertion`, refused when it would change a field not in `decided`.

    `decided` is the set of field names the review decided for this assertion (the names `sync_assertion` returns).
    The sync runs inside a savepoint; when any changed field is not decided, the savepoint is rolled back, so nothing
    of this assertion is written, and UndecidedField names each undecided field. Before F147 the live applier wrote
    such a field and only listed it afterwards ("undecided" in its log); the defect reached the store 4 times
    (4d969d9, ed5ab01, aabdd49, d740d72). Every applier from Sprint 18 on writes a stored assertion through this
    function; the one-time appliers of Sprints 9 to 17 are frozen by `tests/test_sync_decided.py`."""
    if not conn.in_transaction:  # so RELEASE below never commits the caller's work on its own
        conn.execute("BEGIN")
    conn.execute("SAVEPOINT sync_decided")
    try:
        changed = sync_verified_assertion(conn, wanted, verified, note, today)
        undecided = [c for c in changed if c not in decided]
        if undecided:
            raise UndecidedField(f"{wanted.id}: no review decided {', '.join(undecided)}; nothing written for it")
    except BaseException:
        if conn.in_transaction:  # SQLite may have rolled the whole transaction back itself (a full disk, an I/O
            conn.execute("ROLLBACK TO sync_decided")  # error); then the savepoint is gone and the first error stands
            conn.execute("RELEASE sync_decided")
        raise
    conn.execute("RELEASE sync_decided")
    return changed


def sync_assertion(conn: sqlite3.Connection, wanted: AssertionRecord, note: str, today: str) -> list[str]:
    """Bring a stored assertion to `wanted`, field by field; return the names
    of the fields that changed (empty when it already matched). The note,
    with those names, is appended to updated_reason.

    Sprint 9 retrospective I4, 2026-10-17: each reading script spelled its
    own sync over a hand-named list of columns, and Task E's lists left out
    citation_context, so a corrected quote never reached the store. The list
    here is derived from the dataclass, so a field cannot be left out.
    `documents`, `supports` and `contradicts` are ADDED to, never removed
    from: other scripts add relations and documents later (F46's merges, the
    synthesis links), which a reading script does not know about and must
    not delete. `context`: when the wanted context is not among the stored
    ones, it replaces them; when it is, any others are kept."""
    _sync_groups_cover_every_field()
    wanted = replace(wanted, value=with_common_names(wanted.value))  # Sprint 13 MV Q4, so a second sync is a no-op
    validate_assertion(wanted)
    rid = wanted.id
    row = conn.execute(f"SELECT {', '.join(_SYNC_RECORD_COLUMNS)}, updated, updated_reason FROM records "
                       "WHERE id = ? AND class = 'assertion'", (rid,)).fetchone()
    if row is None:
        raise ValueError(f"{rid}: no stored assertion to sync")
    *row, updated, reason = row
    last = last_change(reason)
    # A format-only note moved `updated` to its own day; the guard reads the day of the last real change instead
    # (fresh-eyes review of 7b2179f: 365 rows full-read on 2026-10-30 or before would have refused a corrected
    # sign-off dated on its review day). A row with no format note keeps `updated`, as before.
    when = updated or ""
    if last != (reason or "").rsplit(" | ", 1)[-1] and _DATE.match(last[:10]):
        when = last[:10]
    if today < decided_day(reason):
        # Sprint 15 Manual Validation: a sync dated before the team lead's decision on this row is a re-apply of
        # older work and is refused, as a full read's is. Without it, re-running sprint12_reading.py (dated
        # 2026-10-23) moved qng-study-scope-toy-model's context back from qc, the team lead's Q6 = 2. A sync dated
        # on or after the decision goes through.
        return []
    if today < requote_day(reason):  # a re-apply of older work would put the older quotes back (REQUOTE_MARK)
        return []
    if FULL_READ_MARK in (reason or "") and (today < when or
                                             (FULL_READ_MARK in last and FULL_READ_MARK not in note
                                              and today == when)):
        # Sprint 13 Task G (F113): a re-read of the whole paper supersedes the
        # partial read an older script entered. Without this, re-running that
        # script (as its own second-apply test does, each with its fixed TODAY)
        # would put the older value back. The test is the date, not the
        # script: a sync dated after the row's last change goes through, so a
        # later correction is never refused (review of 0765e9a). A sync dated
        # on or before it is a re-apply of work the full read superseded: the
        # row is left as it is and, as for a sync that finds nothing to change,
        # no history is appended. Task G's own sync is held to the date too
        # (review of 6d8dec7): each apply re-syncs every reviewed group at its
        # review date, which must not undo a later correction; on the same
        # day it goes through, so a correction within Task G still lands. The
        # same-day refusal asks whether the row's LAST change was the full read,
        # not whether one is anywhere in its history (review of 9c79048): a
        # second correction on the day of a first one is not a re-apply.
        return []
    changed = [c for c, have in zip(_SYNC_RECORD_COLUMNS, row) if have != getattr(wanted, c)]
    for column in changed:
        conn.execute(f"UPDATE records SET {column} = ? WHERE id = ?", (getattr(wanted, column), rid))
    row = conn.execute(f"SELECT {', '.join(_SYNC_FIELD_COLUMNS)} FROM assertion_fields WHERE record_id = ?",
                       (rid,)).fetchone()
    if row is None:
        raise ValueError(f"{rid}: no assertion_fields row to sync")
    # One UPDATE for every changed column: the table's CHECK ties claim_type to search_scope, so a row moving to
    # 'absence' column by column failed on the claim_type step before its search_scope was set (Sprint 13 trial
    # apply of Task G, 2026-10-27).
    fields = [column for column, have in zip(_SYNC_FIELD_COLUMNS, row) if have != getattr(wanted, column)]
    if fields:
        conn.execute(f"UPDATE assertion_fields SET {', '.join(f'{c} = ?' for c in fields)} WHERE record_id = ?",
                     (*(getattr(wanted, c) for c in fields), rid))
        changed += fields
    documents = {r[0] for r in conn.execute("SELECT document FROM assertion_documents WHERE record_id = ?", (rid,))}
    new_documents = [d for d in wanted.documents if d not in documents]
    for document in new_documents:
        conn.execute("INSERT INTO assertion_documents (record_id, document) VALUES (?, ?)", (rid, document))
    if new_documents:
        changed.append("documents")
    for relation in _SYNC_RELATIONS:
        have = {r[0] for r in conn.execute("SELECT to_assertion_id FROM assertion_relations WHERE "
                                           "from_assertion_id = ? AND relation = ?", (rid, relation))}
        new_targets = [t for t in getattr(wanted, relation) if t not in have]
        for target in new_targets:
            conn.execute("INSERT INTO assertion_relations (from_assertion_id, to_assertion_id, relation) "
                         "VALUES (?, ?, ?)", (rid, target, relation))
        if new_targets:
            changed.append(relation)
    if not conn.execute("SELECT 1 FROM record_contexts WHERE record_id = ? AND context_id = ?",
                        (rid, wanted.context)).fetchone():
        # A corrected context replaces the stored ones: adding it beside the
        # wrong one would leave the wrong one in place for good (review of
        # 3a455ce). A record already carrying the wanted context keeps any
        # others it was given.
        conn.execute("DELETE FROM record_contexts WHERE record_id = ?", (rid,))
        conn.execute("INSERT INTO record_contexts (record_id, context_id) VALUES (?, ?)", (rid, wanted.context))
        changed.append("context")
    if changed:
        append_updated_reason(conn, rid, f"{note} (fields: {', '.join(changed)})", today)
    return changed


# --- ADR-0005 A4 (Sprint 6 Task E): writers for the child rows added after a
# paper exists. Each validates, then writes; none commits.

def add_read(conn: sqlite3.Connection, record_id: str, reader: str, read_on: str, extent: str,
             detail: str = "") -> None:
    """Record how far `reader` read the source on `read_on` (ADR-0005 A4 (c))."""
    validate_read(record_id, reader, read_on, extent, detail)
    conn.execute("INSERT INTO paper_reads (record_id, reader, read_on, extent, detail) VALUES (?, ?, ?, ?, ?)",
                 (record_id, reader, read_on, extent, detail or ""))


def add_found_via(conn: sqlite3.Connection, record_id: str, route: str, cited_as: str | None = None) -> None:
    """One more route by which the source was found (field 1), with how
    that route cited it (field 8)."""
    if not (route or "").strip():
        raise ValueError(f"paper {record_id!r}: a found_via route is blank; name the collection and locator.")
    conn.execute("INSERT INTO paper_found_via (record_id, route, cited_as) VALUES (?, ?, ?)",
                 (record_id, route, cited_as))


def record_probe(conn: sqlite3.Connection, record_id: str, field_name: str, value: str, provider: str,
                 probed_on: str, anchor: str | None = None) -> None:
    """Keep the last result of a computed field's probe (the probe rule,
    ADR-0005 A4 (b)). Replaces the previous result for that field: a probe
    row is a dated measurement, and a newer measurement supersedes it. A
    hand-origin status (provider 'hand') must carry its anchor."""
    if field_name not in PROBE_FIELDS:
        raise ValueError(f"paper {record_id!r}: probe field {field_name!r} is not one of {PROBE_FIELDS}.")
    if field_name == "publication_status" and value not in PUBLICATION_STATUSES:
        raise ValueError(f"paper {record_id!r}: publication_status {value!r} is not one of {PUBLICATION_STATUSES}.")
    if not (value or "").strip() or not (provider or "").strip():
        raise ValueError(f"paper {record_id!r}: a {field_name} probe needs its value and the provider that answered.")
    if not _DATE.match(probed_on or ""):
        raise ValueError(f"paper {record_id!r}: probed_on {probed_on!r} must be YYYY-MM-DD.")
    if provider == "hand" and not (anchor or "").strip():
        raise ValueError(f"paper {record_id!r}: a hand-recorded {field_name} must name where it was read (anchor).")
    conn.execute(
        "INSERT INTO paper_probes (record_id, field, value, provider, probed_on, anchor) VALUES (?, ?, ?, ?, ?, ?) "
        "ON CONFLICT(record_id, field) DO UPDATE SET value = excluded.value, provider = excluded.provider, "
        "probed_on = excluded.probed_on, anchor = excluded.anchor",
        (record_id, field_name, value, provider, probed_on, anchor))


def add_source_link(conn: sqlite3.Connection, from_id: str, to_id: str, link_type: str, evidence: str) -> None:
    """A typed link between two SOURCE records (field 6), carrying the
    sentence that establishes it. Removing it never touches either record."""
    if link_type not in LINK_TYPES:
        raise ValueError(f"source link {from_id!r} -> {to_id!r}: type {link_type!r} is not one of {LINK_TYPES}.")
    if not (evidence or "").strip():
        raise ValueError(f"source link {from_id!r} -> {to_id!r}: carry the sentence that establishes it.")
    conn.execute("INSERT INTO source_links (from_id, to_id, link_type, evidence) VALUES (?, ?, ?, ?)",
                 (from_id, to_id, link_type, evidence))
