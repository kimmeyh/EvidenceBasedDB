"""F156 (Sprint 20 Task C, q5 = a): the two Cyc values read from code are computed by resolvers in
`store/resolvers.py` and stored with how they were computed (CLAUDE.md, ADR-0004 A11). The source's SHA-256 is
compared first; the value is computed again only when it differs, then compared with the stored value. A changed
constant or count in a copy of the source turns its test red."""
from __future__ import annotations

import gzip
import shutil
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from store import resolvers  # noqa: E402

HEUR = "cyc-2009-thirteen-weighted-strategic-heuristics"
HL = "cyc-22-predicates-have-special-hl-support"

JAVA = """  public static final SubLObject init() {
    declare_strategic_heuristic($kw25$SHALLOW_AND_CHEAP, $list26);
    declare_strategic_heuristic($kw36$OCCAMS_RAZOR, $list37);
    declare_strategic_heuristic($kw94$SKOLEM_COUNT, $list95);
  }
  public static final SubLList $list26 = list(makeKeyword("FUNCTION"), makeSymbol("S"), makeKeyword("SCALING-FACTOR"), ONE_INTEGER, makeKeyword("PRETTY-NAME"), makeString("Shallow And Cheap"), makeKeyword("COMMENT"), makeString("c"));
  public static final SubLList $list37 = list(makeKeyword("FUNCTION"), makeSymbol("O"), makeKeyword("SCALING-FACTOR"), makeInteger(250), makeKeyword("PRETTY-NAME"), makeString("Occam's Razor"), makeKeyword("COMMENT"), makeString("c"));
  public static final SubLList $list95 = list(makeKeyword("FUNCTION"), makeSymbol("K"), makeKeyword("SCALING-FACTOR"), makeInteger(300000), makeKeyword("PRETTY-NAME"), makeString("# of Skolems"), makeKeyword("COMMENT"), makeString("c"));
"""
STATED = "The tactician declares three heuristics with scaling factors: Shallow And Cheap 1, Occam's Razor 250, " \
         "number of Skolems 300,000"


def _owl(path: Path, n: int) -> Path:
    line = f'        <rdf:type rdf:resource="{resolvers.HL_PREDICATE}"/>\n'
    other = '        <rdf:type rdf:resource="Mx4rvViI_pwpEbGdrcN5Y29ycA"/>\n'
    with gzip.open(path, "wt", encoding="utf-8") as f:
        f.write("<rdf:RDF>\n" + line * n + other * 3 + "</rdf:RDF>\n")
    return path


def test_the_factors_are_read_from_the_list_constants_and_held_by_the_stated_value(tmp_path):
    src = tmp_path / "h.java"
    src.write_text(JAVA, encoding="utf-8")
    got = resolvers.strategic_heuristic_factors(src)
    assert got == {"Shallow And Cheap": 1, "Occam's Razor": 250, "# of Skolems": 300000}
    assert resolvers.holds(HEUR, STATED, got)


def test_a_changed_constant_is_found_once_the_sha_differs(tmp_path, monkeypatch):
    """Proven red 2026-12-04: with check_computed trusting the recorded value whatever the SHA (INJECTED, the SHA
    comparison replaced by True), this test, the count test and the real-source copy test reported "unchanged"."""
    src = tmp_path / "h.java"
    src.write_text(JAVA, encoding="utf-8")
    monkeypatch.setitem(resolvers.COMPUTED, HEUR, {**resolvers.COMPUTED[HEUR], "sha256": resolvers.file_sha256(src),
                                                   "value": resolvers.strategic_heuristic_factors(src)})
    assert resolvers.check_computed(HEUR, STATED, src)[0] == "unchanged"
    src.write_text(JAVA + "  // a comment, the values unchanged\n", encoding="utf-8")
    assert resolvers.check_computed(HEUR, STATED, src)[0] == "matches"
    src.write_text(JAVA.replace("makeInteger(250)", "makeInteger(251)"), encoding="utf-8")
    status, detail = resolvers.check_computed(HEUR, STATED, src)
    assert status == "differs" and "251" in detail


def test_a_changed_count_is_found_once_the_sha_differs(tmp_path, monkeypatch):
    src = _owl(tmp_path / "o.owl.gz", 22)
    assert resolvers.hl_predicate_count(src) == 22
    stated = "OpenCyc's knowledge base names 22 predicates with special HL support"
    monkeypatch.setitem(resolvers.COMPUTED, HL, {**resolvers.COMPUTED[HL], "sha256": resolvers.file_sha256(src)})
    assert resolvers.check_computed(HL, stated, src)[0] == "unchanged"
    _owl(src, 21)
    assert resolvers.check_computed(HL, stated, src)[0] == "differs"


def test_a_stored_value_that_no_longer_states_the_computed_value_differs(tmp_path, monkeypatch):
    src = _owl(tmp_path / "o.owl.gz", 22)
    monkeypatch.setitem(resolvers.COMPUTED, HL, {**resolvers.COMPUTED[HL], "sha256": resolvers.file_sha256(src)})
    assert resolvers.check_computed(HL, "names 23 predicates", src)[0] == "differs"


@pytest.mark.live_store
@pytest.mark.parametrize("aid", sorted(resolvers.COMPUTED))
def test_each_stored_value_holds_against_its_source(live_conn, aid):
    """The live store and the local sources (GitHubRepos, outside this repository)."""
    value = live_conn.execute("SELECT value FROM records WHERE id = ?", (aid,)).fetchone()[0]
    status, detail = resolvers.check_computed(aid, value)
    assert status in ("unchanged", "matches"), detail


@pytest.mark.live_store
def test_a_changed_constant_in_a_copy_of_the_real_source_turns_red(live_conn, tmp_path):
    """The card's acceptance, on a copy of the real Java file: Occam's Razor 250 changed to 251."""
    value = live_conn.execute("SELECT value FROM records WHERE id = ?", (HEUR,)).fetchone()[0]
    copy = tmp_path / "inference_strategic_heuristics.java"
    shutil.copyfile(resolvers.CYC_HEURISTICS_JAVA, copy)
    text = copy.read_text(encoding="utf-8", errors="replace")
    assert text.count("makeInteger(250)") == 1
    copy.write_text(text.replace("makeInteger(250)", "makeInteger(251)"), encoding="utf-8")
    assert resolvers.check_computed(HEUR, value, copy)[0] == "differs"


def test_the_audit_never_sends_a_computed_value():
    """`scripts/f146_checks.py audit` hands out `sendable(high)`: both computed ids are left out, a quoted item is
    kept, an unquoted one is not. The fresh-eyes review of f2cbeb0 found the first version of this test only searched
    the file's text. Proven red 2026-12-04: with `sendable` keeping computed ids (INJECTED, its `and r not in
    resolvers.COMPUTED` removed), this test named both."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("f146_checks", ROOT / "scripts" / "f146_checks.py")
    f146 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(f146)
    high = {HEUR: {"quotes": '"q" (p.1)'}, HL: {"quotes": '"q" (p.1)'}, "kept": {"quotes": '"q" (p.1)'},
            "unquoted": {"quotes": " "}}
    assert set(f146.sendable(high)) == {"kept"}
