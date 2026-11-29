"""Sprint 19 (INTAKE section 82): every quote check uses one pdftotext, whatever shell runs it. Git Bash and
PowerShell found two different ones (Xpdf 4.00 and Poppler 24.04), whose text layers differ, so g677's quotes passed
its reader's check and failed the coordinator's."""
from __future__ import annotations

import subprocess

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


def test_every_extraction_and_its_cache_key_go_through_the_pin(monkeypatch):
    """Proven red 2026-11-28: with _pdftotext_version calling "pdftotext" again (INJECTED), the call list held
    "pdftotext", not the pinned name, and this test failed."""
    calls = []

    def fake_run(cmd, *a, **k):
        calls.append(cmd[0])
        return subprocess.CompletedProcess(cmd, 0, b"pdftotext version 4.00", b"")

    monkeypatch.setattr(quotes, "pdftotext_exe", lambda: "PINNED")
    monkeypatch.setattr(quotes.subprocess, "run", fake_run)
    quotes._pdftotext_version()
    assert calls == ["PINNED"]
