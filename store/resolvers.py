"""Determinate-fact resolvers (Sprint 1 Task G).

CLAUDE.md standing rule: "Determinate facts are COMPUTED, never stored. If
a command or an artifact can answer it, the database holds a resolver, not
a copy." ADR-0004's own motivating evidence names the amendment count
specifically: A19 records that "the amendment count changed and had to be
corrected in every document that named it." Storing it as a value in this
store would reproduce the exact defect this system exists against --
resolving it live from the consumer repository's own amendment log is the
alternative.

READ-ONLY. Per CLAUDE.md's 2026-09-15 standing rule, this repository's
sessions may read hsbc-quantum-fraud-2026 but never write to it; every
function here only reads files under that repository, never writes.
"""
from __future__ import annotations

import gzip
import hashlib
import re
import unicodedata
from pathlib import Path

CONSUMER_REPO_PREREGISTRATION = Path(
    r"D:\Data\Harold\github\hsbc-quantum-fraud-2026\experiments\PREREGISTRATION.md"
)

# Matches the amendment log's actual line format, e.g.
# "- 2026-08-30 (A1): Freeze recorded. ..." -- verified against the live
# file rather than assumed, since an earlier guess at the format
# ("**A#**") matched zero lines against the real document.
_AMENDMENT_LINE = re.compile(r"^- \d{4}-\d{2}-\d{2} \(A\d+\):", re.MULTILINE)


def consumer_amendment_count(path: Path = CONSUMER_REPO_PREREGISTRATION) -> int:
    """Count the amendment log entries in the consumer repository's frozen
    preregistration, computed live from the document rather than stored.

    Raises FileNotFoundError if the consumer repository is not present on
    this machine (e.g. a fresh clone of EvidenceBasedDB elsewhere) --
    callers that need a value regardless should catch this and report the
    resolver as unavailable, never substitute a remembered number.
    """
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. This resolver reads the consumer repository "
            "live and does not cache a fallback value -- a remembered "
            "number is exactly the defect (A19) this resolver exists to "
            "avoid reproducing."
        )
    text = path.read_text(encoding="utf-8")
    return len(_AMENDMENT_LINE.findall(text))


# ---------------------------------------------------------------------------
# ADR-0004 A6 (2026-10-03, Sprint 6 Task E): the two computed certainty caps.
# Stored `certainty` stays the assessor's GRADE judgment; these are a second,
# mechanical reading beside it, exported as derived keys and never written
# back into the store.

LEVELS = ("high", "moderate", "low", "very-low")
_RANK = {level: i for i, level in enumerate(LEVELS)}
_UNUSABLE = ("withdrawn", "retracted")


def certainty_caps(conn) -> dict[str, tuple[str, str]]:
    """{assertion id: (cap, reason)} for every assertion a cap LOWERS, and
    for every UNRATED assertion a cap applies to (with no stored judgment,
    the cap is the only reading there is, even when it is `high`).

    Synthesis cap (A6 (c)): a synthesized assertion is no stronger than the
    weakest assertion that `supports` it (Cyc's strength_combine), each
    input read at its own retraction floor when one applies. An unrated
    input counts as very-low: an input nobody graded cannot lift the
    conclusion. Retraction floor (A6 (d)): an assertion whose every
    yielding source has publication_status withdrawn or retracted is
    very-low. Three queries, whatever the store's size."""
    certainty = {r[0]: r[1] for r in conn.execute("SELECT id, certainty FROM records WHERE class = 'assertion'")}
    caps: dict[str, list[tuple[str, str]]] = {}

    # The retraction floor first: a synthesis inherits it through its inputs
    # (fresh-eyes review, 2026-10-03: an input stored `high` whose every
    # source is retracted must not lift the learning built on it).
    sources_of: dict[str, list[tuple[str, str | None]]] = {}
    for assertion_id, paper_id, status in conn.execute(
            "SELECT y.assertion_id, y.paper_id, p.value FROM paper_yields y "
            "LEFT JOIN paper_probes p ON p.record_id = y.paper_id AND p.field = 'publication_status' "
            "ORDER BY y.assertion_id, y.paper_id"):
        sources_of.setdefault(assertion_id, []).append((paper_id, status))
    floored = set()
    for assertion_id, sources in sources_of.items():
        if all(status in _UNUSABLE for _, status in sources):
            floored.add(assertion_id)
            caps.setdefault(assertion_id, []).append(("very-low", (
                "retraction floor (ADR-0004 A6 (d)): every yielding source is withdrawn or retracted ("
                + ", ".join(f"{p}: {s}" for p, s in sources) + ")")))

    def effective(assertion_id: str) -> int:
        return 3 if assertion_id in floored else _RANK.get(certainty.get(assertion_id), 3)

    inputs: dict[str, list[str]] = {}
    for target, source in conn.execute(
            "SELECT a.to_assertion_id, a.from_assertion_id FROM assertion_relations a "
            "JOIN assertion_fields f ON f.record_id = a.to_assertion_id "
            "WHERE a.relation = 'supports' AND f.derivation = 'synthesized' "
            "ORDER BY a.to_assertion_id, a.from_assertion_id"):
        inputs.setdefault(target, []).append(source)
    for target, sources in inputs.items():
        weakest = max(effective(s) for s in sources)
        at_floor = [s for s in sources if effective(s) == weakest]
        caps.setdefault(target, []).append((LEVELS[weakest], (
            f"synthesis cap (ADR-0004 A6 (c)): no stronger than its weakest supporting input, "
            f"{LEVELS[weakest]} ({', '.join(at_floor)})")))

    out = {}
    for assertion_id, found in caps.items():
        stored = _RANK.get(certainty.get(assertion_id), -1)  # unrated: any cap applies
        lowering = [(cap, why) for cap, why in found if _RANK[cap] > stored]
        if lowering:
            cap = LEVELS[max(_RANK[c] for c, _ in lowering)]
            out[assertion_id] = (cap, "; ".join(why for _, why in lowering))
    return out


# ---------------------------------------------------------------------------
# ADR-0004 A9 (2026-10-15, Sprint 9 Task I, F56; team lead, plan Q6 = 1): the
# computed "corroborated" flag. It is shown beside the stored certainty and
# never moves it; the assessor decides any upgrade and records the reason.

_INITIALS = re.compile(r"^(?:[A-Z]\.?-?)+$|^[A-Z][a-z]?\.?$")
_ORG_NOISE = re.compile(r"\b(?:inc|ltd|llc|corp|corporation|co|gmbh|plc|the)\b")


def _org_keys(name: str) -> set[str]:
    """An organization's comparable forms: its first comma part, lower-case,
    punctuation and legal-form words removed, and the initials of every word
    of a name with two or more words. "Quantum Computing Inc., Leesburg"
    gives {"quantum computing", "qci"}, so it meets "QCi" (live store,
    2026-10-15: the Dirac-3 guide's author is "QCi", the Dirac-3S guide's
    "Quantum Computing Inc.")."""
    words = re.sub(r"[^\w\s]", " ", name.split(",")[0].lower()).split()
    keys = {" ".join(_ORG_NOISE.sub(" ", " ".join(words)).split())}
    if len(words) >= 2:
        keys.add("".join(w[0] for w in words))
    return {k for k in keys if k}


_GENERIC = {"university", "institute", "department", "school", "center", "centre", "laboratory", "college",
            "research", "faculty", "division", "group"}


def _orgs_shared(a: set[str], b: set[str]) -> set[str]:
    """Organizations two papers share: equal keys, or one key's words leading
    the other's ("d wave" and "d wave systems"), unless the shorter is a
    single generic word ("university")."""
    shared = a & b
    for x in a:
        for y in b:
            short, long_ = sorted((x.split(), y.split()), key=len)
            if short != long_ and long_[:len(short)] == short and not (len(short) == 1 and short[0] in _GENERIC):
                shared.add(" ".join(short))
    return shared


_FOLD = str.maketrans({"ł": "l", "Ł": "L", "ø": "o", "Ø": "O", "đ": "d", "Đ": "D", "ß": "ss"})
_PAREN = re.compile(r"^(.*?)\s*\((.*)\)\s*$")


def _fold(text: str) -> str:
    """Accents removed, so "Brandão" and "Brandao" are one author (review of
    79ae0d4: 18 family names appear in the store in both spellings)."""
    decomposed = unicodedata.normalize("NFKD", text.translate(_FOLD))
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def _people_and_orgs(citation: str) -> tuple[set[str], set[str]]:
    """(author family names, corporate authors) from a rendered citation:
    the part before the quoted title, read as "Family, I." pairs; a name
    with no initials after it is a corporate author. An affiliation written
    after the initials, "Neven, H. (Google Inc.)", is an organization of
    that paper and leaves the author in place (review of 79ae0d4)."""
    head = _fold(citation.split(', "')[0]) if ', "' in citation else ""
    toks = [t.strip() for t in head.split(",") if t.strip()]
    people, orgs, i = set(), set(), 0
    while i < len(toks):
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        m = _PAREN.match(nxt)
        initials, affiliation = (m.group(1), m.group(2)) if m else (nxt, "")
        if toks[i].lower().startswith("et al"):
            i += 1
        elif nxt and _INITIALS.match(initials.replace(" ", "")):
            people.add(toks[i].lower())
            if affiliation:
                orgs |= _org_keys(affiliation)
            i += 2
        else:
            orgs |= _org_keys(toks[i])
            i += 1
    return people, orgs


def corroboration(conn) -> dict[str, dict[str, list[tuple[str, str]]]]:
    """{assertion id: {"by": [(supporter, why)], "not_counted": [(supporter,
    why)]}} for every assertion that another assertion `supports`.

    A supporter corroborates when it is rated at the same or a higher
    certainty AND independent: both come from papers, no paper is shared,
    both name their authors and no family name is shared, and no
    organization is shared (corporate authors and registry affiliations,
    compared by name and by initials). When either is a vendor's claim
    about its own product, both sides must name their organizations, or
    independence from the vendor cannot be shown and the supporter is not
    counted. Unknown is never independent."""
    rows = {r[0]: (r[1], r[2]) for r in conn.execute(
        "SELECT r.id, r.certainty, f.claim_type FROM records r LEFT JOIN assertion_fields f ON f.record_id = r.id "
        "WHERE r.class = 'assertion'")}
    papers: dict[str, set[str]] = {}
    for aid, pid in conn.execute("SELECT assertion_id, paper_id FROM paper_yields"):
        papers.setdefault(aid, set()).add(pid)
    citation = {r[0]: r[1] or "" for r in conn.execute(
        "SELECT r.id, r.provenance FROM records r WHERE r.class = 'paper'")}
    affil: dict[str, set[str]] = {}
    for pid, value in conn.execute("SELECT record_id, value FROM paper_probes WHERE field = 'affiliations'"):
        affil[pid] = {k for part in value.split(";") for k in _org_keys(part)}

    def side(aid: str) -> tuple[set[str], set[str], set[str]]:
        ps = papers.get(aid, set())
        people, orgs = set(), set()
        for pid in ps:
            pe, og = _people_and_orgs(citation.get(pid, ""))
            people |= pe
            orgs |= og | affil.get(pid, set())
        return ps, people, orgs

    def independent(x: str, y: str) -> tuple[bool, str]:
        (px, ax, ox), (py, ay, oy) = side(x), side(y)
        if not px or not py:
            return False, "not both from papers"
        if px & py:
            return False, f"same paper ({', '.join(sorted(px & py))})"
        if not ax or not ay:
            # A corporate or repository name shows overlap but cannot show
            # independence (live store, 2026-10-15: two of the team lead's own
            # project documents, cited by repository name, read as independent).
            return False, "no named author on one side"
        if ax & ay:
            return False, f"shared author(s): {', '.join(sorted(ax & ay))}"
        if _orgs_shared(ox, oy):
            return False, f"shared organization(s): {', '.join(sorted(_orgs_shared(ox, oy)))}"
        if "vendor-self-claim" in (rows[x][1], rows[y][1]) and not (ox and oy):
            return False, "a vendor's own claim, and one side names no organization, so independence is not shown"
        if not (ox and oy):
            return True, "different papers and authors; organizations not recorded on one side, so not compared"
        return True, "different papers, authors and organizations"

    out: dict[str, dict[str, list[tuple[str, str]]]] = {}
    for y, x in conn.execute("SELECT from_assertion_id, to_assertion_id FROM assertion_relations "
                             "WHERE relation = 'supports' ORDER BY to_assertion_id, from_assertion_id"):
        entry = out.setdefault(x, {"by": [], "not_counted": []})
        cx, cy = rows.get(x, (None, None))[0], rows.get(y, (None, None))[0]
        if cx not in _RANK or cy not in _RANK:
            entry["not_counted"].append((y, "unrated"))
        elif _RANK[cy] > _RANK[cx]:
            entry["not_counted"].append((y, f"rated lower ({cy} against {cx})"))
        else:
            ok, why = independent(x, y)
            entry["by" if ok else "not_counted"].append((y, why))
    return out


def synthesis_input_problems(conn) -> list[str]:
    """A6 (b): every synthesized assertion has at least two `supports`
    inputs. Not a door check: the rebuild writes relations after every
    assertion exists. One line per problem; empty means none."""
    rows = conn.execute(
        "SELECT f.record_id, (SELECT COUNT(*) FROM assertion_relations a "
        "  WHERE a.to_assertion_id = f.record_id AND a.relation = 'supports') AS n "
        "FROM assertion_fields f WHERE f.derivation = 'synthesized' ORDER BY f.record_id")
    return [f"{r[0]}: {r[1]} supporting input(s), at least 2 required" for r in rows if r[1] < 2]


# F156 (Sprint 20 Task C, q5 = a; ADR-0004 A11 and ADR-0005 A12, 2026-12-04): two values read from code, computed by
# a resolver and stored with how they were computed. Each is computed again only on evidence: its source's SHA-256
# differs from the one recorded here. Neither can pass the quote check (it reads one document's text, and a count is
# never in a quote), so `scripts/f146_checks.py` lists these ids as computed and never sends them to the audit.
# READ-ONLY: both sources sit outside this repository, under `D:\Data\Harold\EvidenceBasedDB\GitHubRepos\`.
CYC_HEURISTICS_JAVA = Path(r"D:\Data\Harold\EvidenceBasedDB\GitHubRepos\larkc-cyc-engine-source\cycl\inference"
                           r"\harness\inference_strategic_heuristics.java")
OPENCYC_OWL = Path(r"D:\Data\Harold\EvidenceBasedDB\GitHubRepos\opencyc-owl\opencyc-latest.owl.gz")
HL_PREDICATE = "Mx4rvjlw8pwpEbGdrcN5Y29ycA"  # OpenCyc's id for the collection HLPredicate

_DECLARE = re.compile(r"declare_strategic_heuristic\(\$kw\d+\$\w+, \$(list\d+)\);")
_NAMED_INTEGERS = {"ZERO_INTEGER": 0, "ONE_INTEGER": 1, "TWO_INTEGER": 2}


def strategic_heuristic_factors(path: Path = CYC_HEURISTICS_JAVA) -> dict[str, int]:
    """pretty name -> scaling factor, for each `declare_strategic_heuristic` call in the Java file, read from the
    `$list` constant the call names."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    out: dict[str, int] = {}
    for name in _DECLARE.findall(text):
        m = re.search(r"public static final SubLList \$" + name + r" = (.*);\s*$", text, re.MULTILINE)
        if m is None:
            raise ValueError(f"{path}: ${name} is declared as a heuristic but never defined")
        body = m.group(1)
        sf = re.search(r'makeKeyword\("SCALING-FACTOR"\), (?:makeInteger\((\d+)\)|(\w+_INTEGER))', body)
        pretty = re.search(r'makeKeyword\("PRETTY-NAME"\), makeString\("([^"]*)"\)', body)
        if sf is None or pretty is None:
            raise ValueError(f"{path}: ${name} has no scaling factor or pretty name")
        out[pretty.group(1)] = int(sf.group(1)) if sf.group(1) else _NAMED_INTEGERS[sf.group(2)]
    return out


def hl_predicate_count(path: Path = OPENCYC_OWL) -> int:
    """The instances of HLPredicate in the OpenCyc OWL export: its `rdf:type` lines, streamed from the archive."""
    mark = f'<rdf:type rdf:resource="{HL_PREDICATE}"/>'
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return sum(1 for line in f if mark in line)


def _factor_names(name: str) -> str:
    return " ".join(name.lower().replace("# of", "number of").split())


def heuristics_stated(value: str) -> dict[str, int]:
    """The stored value's "Name N" pairs ("Occam's Razor 250, Magic Wand 1,000"), names normalized as above."""
    listed = value.split(":", 1)[1]
    return {_factor_names(m.group(1)): int(m.group(2).replace(",", ""))
            for m in re.finditer(r"\s*([^,\d][^,]*?) (\d[\d,]*)(?:,|\s*$)", listed)}


def count_stated(value: str) -> int:
    m = re.search(r"names (\d+) predicates", value)
    if m is None:
        raise ValueError(f"no count in {value!r}")
    return int(m.group(1))


# Each entry holds the four things the amended rule asks: the resolver, its source, the source's SHA-256 when
# computed and the date computed, with the value it returned.
COMPUTED = {
    "cyc-2009-thirteen-weighted-strategic-heuristics": {
        "resolver": "store.resolvers.strategic_heuristic_factors", "source": str(CYC_HEURISTICS_JAVA),
        "sha256": "b2770b56ad515a1607e834598e1c8b52d6c666c8e8e49d92236c7594b13aa241", "computed_on": "2026-12-04",
        "value": {"Shallow And Cheap": 1, "Completeness": 1, "Occam's Razor": 250, "Magic Wand": 1000,
                  "Backtracking Considered Harmful": 10000, "backchainRequired": 10000,
                  "highlyRelevantAssertion": 10000, "highlyRelevantTerm": 10000, "Historical Utility": 20000,
                  "Rule Connectedness": 20000, "# of Literals": 10000, "# of Rule Literals": 10000,
                  "# of Skolems": 300000}},
    "cyc-22-predicates-have-special-hl-support": {
        "resolver": "store.resolvers.hl_predicate_count", "source": str(OPENCYC_OWL),
        "sha256": "ba39278d79134649050ce994c86b6c1ffb28df6f4f8999abf8f601f739d11c1d", "computed_on": "2026-12-04",
        "value": 22},
}
_RESOLVE = {"cyc-2009-thirteen-weighted-strategic-heuristics": strategic_heuristic_factors,
            "cyc-22-predicates-have-special-hl-support": hl_predicate_count}


def holds(assertion_id: str, stored_value: str, value) -> bool:
    """Does the stored assertion's value state the computed value?"""
    if assertion_id == "cyc-2009-thirteen-weighted-strategic-heuristics":
        return heuristics_stated(stored_value) == {_factor_names(k): v for k, v in value.items()}
    if assertion_id == "cyc-22-predicates-have-special-hl-support":
        return count_stated(stored_value) == value
    raise KeyError(assertion_id)


def file_sha256(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def check_computed(assertion_id: str, stored_value: str, source=None) -> tuple[str, str]:
    """("unchanged" | "matches" | "differs", detail). The source's SHA-256 is compared first; only when it differs
    from the recorded one is the value computed again, then compared with the stored value."""
    entry = COMPUTED[assertion_id]
    source = Path(source or entry["source"])
    sha = file_sha256(source)
    if sha == entry["sha256"]:
        value = entry["value"]
        if not holds(assertion_id, stored_value, value):
            return "differs", f"the stored value no longer states the value computed on {entry['computed_on']}"
        return "unchanged", f"{source.name} unchanged since {entry['computed_on']} (SHA-256 {sha[:12]})"
    value = _RESOLVE[assertion_id](source)
    if holds(assertion_id, stored_value, value):
        return "matches", f"{source.name} changed (SHA-256 {sha[:12]}); computed again, the stored value holds"
    return "differs", f"{source.name} changed (SHA-256 {sha[:12]}); computed again: {value!r}"
