"""Sprint 19 (INTAKE section 82): every quote check uses one pdftotext, whatever shell runs it. Git Bash and
PowerShell found two different ones (Xpdf 4.00 and Poppler 24.04), whose text layers differ, so g677's quotes passed
its reader's check and failed the coordinator's."""
from __future__ import annotations

import subprocess

import pytest

from store import quotes


def test_the_pinned_pdftotext_is_used_when_present(tmp_path, monkeypatch):
    """Proven red 2026-11-28: with pdftotext_exe() returning "pdftotext" (INJECTED), the first assertion failed."""
    exe = tmp_path / "pdftotext.exe"
    exe.write_bytes(b"")
    monkeypatch.delenv("EBDB_PDFTOTEXT", raising=False)
    monkeypatch.setattr(quotes, "_XPDF", str(exe))
    assert quotes.pdftotext_exe() == str(exe)
    monkeypatch.setattr(quotes, "_XPDF", str(tmp_path / "absent.exe"))
    assert quotes.pdftotext_exe() == "pdftotext"  # CI: the PATH's, as before


def test_the_environment_overrides_the_pin(tmp_path, monkeypatch):
    monkeypatch.setattr(quotes, "_XPDF", str(tmp_path))
    monkeypatch.setenv("EBDB_PDFTOTEXT", "my-pdftotext")
    assert quotes.pdftotext_exe() == "my-pdftotext"


@pytest.fixture
def fresh_version():
    """_pdftotext_version is lru_cached: clear it on both sides, so the test neither reads a real version cached
    by an earlier test nor leaves its fake one for a later test (fresh-eyes review)."""
    quotes._pdftotext_version.cache_clear()
    yield
    quotes._pdftotext_version.cache_clear()


def test_every_extraction_and_its_version_go_through_the_pin(tmp_path, monkeypatch, fresh_version):
    """Proven red 2026-11-28: with _pdftotext_version calling "pdftotext" again (INJECTED), the call list held
    "pdftotext", not the pinned name, and this test failed."""
    calls = []

    def fake_run(cmd, *a, **k):
        calls.append(cmd[0])
        return subprocess.CompletedProcess(cmd, 0, b"pdftotext version 4.00", b"")

    pdf = tmp_path / "a.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    monkeypatch.setattr(quotes, "pdftotext_exe", lambda: "PINNED")
    monkeypatch.setattr(quotes.subprocess, "run", fake_run)
    monkeypatch.setattr(quotes, "text_cache_dir", lambda: tmp_path / "cache")
    quotes._pdftotext(str(pdf), layout=False)
    assert calls == ["PINNED", "PINNED"]  # the version, then the extraction


def test_the_cache_key_does_not_hold_the_programs_path(tmp_path, monkeypatch, fresh_version):
    """The same pdftotext named by two paths reads one cache entry: the key is the version and the options.
    Proven red 2026-11-28: with the key built from cmd[:-2] again (INJECTED), the second call missed."""
    def fake_run(cmd, *a, **k):
        return subprocess.CompletedProcess(cmd, 0, b"pdftotext version 4.00", b"")

    pdf = tmp_path / "a.pdf"
    pdf.write_bytes(b"%PDF-1.4 fake")
    monkeypatch.setattr(quotes.subprocess, "run", fake_run)
    monkeypatch.setattr(quotes, "text_cache_dir", lambda: tmp_path / "cache")
    monkeypatch.setattr(quotes, "pdftotext_exe", lambda: r"C:\one\pdftotext.exe")
    quotes._pdftotext(str(pdf), layout=False)
    before = quotes.CACHE_MISSES["pdftotext"]
    monkeypatch.setattr(quotes, "pdftotext_exe", lambda: "pdftotext")
    quotes._pdftotext(str(pdf), layout=False)
    assert quotes.CACHE_MISSES["pdftotext"] == before
