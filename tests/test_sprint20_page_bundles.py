"""Sprint 20 Task A (INTAKE_WORKFLOW.md section 85): a web page's bundle holds every source with its SHA-256, in a
fixed order, and a written bundle is never rewritten with other text (a read may already quote it).

CI-safe: the sources are temporary files, and the part texts are given, so no OCR engine or pdftotext is needed."""
from __future__ import annotations

import hashlib
import importlib.util
import io
import tarfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("page_bundles", ROOT / "scripts" / "sprint20_page_bundles.py")
pb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pb)


def test_a_bundle_names_every_source_with_its_sha256_in_order(tmp_path):
    """Proven red 2026-12-04: with `bundle` hashing the file's path instead of its bytes (INJECTED), the SHA-256
    assertion failed; with the parts written in reverse order, the order assertion failed."""
    page, doc = tmp_path / "page.html", tmp_path / "case.pdf"
    page.write_bytes(b"<p>page</p>")
    doc.write_bytes(b"%PDF case")
    parts = [("page", str(page)), ("document", str(doc))]
    text = pb.bundle("r1", parts, text_of=lambda k, s: f"TEXT OF {Path(s).name}")
    for i, f in enumerate((page, doc), 1):
        assert f"{i}. " in text and f"SHA-256 {hashlib.sha256(f.read_bytes()).hexdigest()}" in text
    assert text.index("TEXT OF page.html") < text.index("TEXT OF case.pdf")
    assert text.index("=== PART 1: page: page.html ===") < text.index("=== PART 2: document: case.pdf ===")


def test_an_archive_member_is_read_from_the_archive(tmp_path):
    archive = tmp_path / "pkg.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        data = b"# README\nThe package solves QUBO problems."
        info = tarfile.TarInfo("pkg/README.md")
        info.size = len(data)
        tar.addfile(info, io.BytesIO(data))
    spec = f"{archive}::pkg/README.md"
    assert "solves QUBO problems" in pb.part_text("member", spec)
    assert pb.sha256(pb.source_bytes("member", spec)) == hashlib.sha256(data).hexdigest()
    with pytest.raises(KeyError):
        pb.member_bytes(f"{archive}::pkg/missing.md")


def test_a_written_bundle_is_never_rewritten_with_other_text(tmp_path):
    """Proven red 2026-12-04: with `write_once` writing over a file that exists (INJECTED), the refusal did not
    come."""
    path = tmp_path / "bundles" / "r1.md"
    assert pb.write_once(path, "one") == "written"
    assert pb.write_once(path, "one") == "unchanged"
    with pytest.raises(ValueError, match="never rewritten"):
        pb.write_once(path, "two")
    assert path.read_text(encoding="utf-8") == "one"


def test_a_bundle_reads_back_as_written_when_a_source_holds_carriage_returns(tmp_path):
    """The portfolio case study's text layer holds a bare "\\r"; a text-mode read turns it into "\\n", so the second
    run refused its own bundle (2026-12-04). Proven red 2026-12-04: without the line-ending normalization in `bundle`
    (INJECTED), the second `write_once` raised."""
    doc = tmp_path / "case.pdf"
    doc.write_bytes(b"%PDF")
    text = pb.bundle("r1", [("document", str(doc))], text_of=lambda k, s: "line one\rline two\r\nline three")
    path = tmp_path / "r1.md"
    assert pb.write_once(path, text) == "written"
    assert pb.write_once(path, text) == "unchanged"


def test_only_the_fetched_files_of_an_image_list_are_bundled(tmp_path):
    (tmp_path / "IMAGES.txt").write_text(
        "https://x/a.png | a.png | 10 | abc | 2026-12-04 | content\n"
        "https://x/b.png | NOT FETCHED | HTTPError: 404 | | 2026-12-04 | content\n"
        "https://x/c.pdf | c.pdf | 20 | def | 2026-12-04 | content\n", encoding="utf-8")
    assert [p.name for p in pb.captured(tmp_path)] == ["a.png", "c.pdf"]
