#!/usr/bin/env python3
r"""Sprint 20 Task A (F114, q3 = a; INTAKE_WORKFLOW.md section 85): one text bundle per web page, so a page is read
with its images and linked documents.

A reader's quotes are checked against ONE file (the brief's `file`; `scripts/sprint13_g_check.py` and
`scripts/full_read_apply.py`). A web page's content can be spread over the saved HTML, the images it shows, the
documents it links (a case-study PDF), and, for QCi's package documentation, many saved sub-pages. The bundle puts
the text of all of them in one `.md` file, in a fixed order, each part under a header that names its file and the
file's SHA-256:

- a saved page: its text as `store.quotes.html_text` gives it;
- a linked PDF: its text layer page by page ("--- <file> p.N ---"), and the OCR text of each thin page;
- an image: its OCR text (`store.ocr.image_text`); the reader also views the image itself with the Read tool;
- a member of a package archive (`.tar.gz`): its text, as the archive holds it.

The bundle is computed from its sources and stored with them (CLAUDE.md, ADR-0004 A11): its header names this
script, each source and each source's SHA-256. A bundle is written once. A later run that would write different
text refuses, because a read may already quote it; a source that changed is new evidence and is decided by the
coordinator, never overwritten silently.

    python scripts/sprint20_page_bundles.py           # what would be written
    python scripts/sprint20_page_bundles.py --write   # write each bundle not yet written
"""
from __future__ import annotations

import hashlib
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from store.quotes import html_text  # noqa: E402

REFS = Path(r"D:\Data\Harold\EvidenceBasedDB\References")
OUT = REFS / "bundles"
APPS = REFS / "QCi-site" / "applications"
DOCS = REFS / "QCi-site" / "package-docs"
MANCILLA = REFS / "2026-12_Mancilla_The-bar-for-quantum-credit-models"
IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg", ".gif", ".webp")
BUILDER = "scripts/sprint20_page_bundles.py"


def captured(folder: Path) -> list[Path]:
    """The files a page's `images/<page>/IMAGES.txt` list names as fetched, in the list's order (section 85)."""
    out = []
    for line in (folder / "IMAGES.txt").read_text(encoding="utf-8").splitlines():
        parts = [x.strip() for x in line.split(" | ")]
        if len(parts) > 1 and parts[1] and parts[1] != "NOT FETCHED":
            out.append(folder / parts[1])
    return out


def package_pages(prefix: str) -> list[Path]:
    """A QCi package's saved documentation: its index page first, then every sub-page saved under the same prefix.
    The same pages saved under the site's other sections (`software-packages__`, `introduction-to-dirac-3__`,
    `entropy-quantum-optimization__`) are copies and are left out."""
    index = DOCS / f"{prefix}__index.html"
    rest = sorted(p for p in DOCS.glob(f"{prefix}__*.html") if p != index)
    return [index, *rest]


def sources() -> dict[str, list[tuple[str, str]]]:
    """record id -> [(kind, path or "archive::member")]; kinds: page, document, image, member."""
    def page_with(page: Path, folder: Path) -> list[tuple[str, str]]:
        out = [("page", str(page))]
        for f in captured(folder):
            out.append(("document" if f.suffix.lower() == ".pdf" else "image", str(f)))
        return out

    eqc_models = REFS / "eqc_models" / "eqc_models-0.21.0.tar.gz"
    members = ["README.md", "docs/source/index.rst", "docs/source/usage.rst", "docs/source/eqc_models.rst",
               "docs/source/modules.rst", "docs/source/dependencies.rst"]
    return {
        "qci-applications-graph-partitioning-on-dirac":
            page_with(APPS / "graph-partitioning-on-dirac.html", APPS / "images" / "graph-partitioning-on-dirac"),
        "qci-applications-portfolio-optimization-on-dirac-3":
            page_with(APPS / "portfolio-optimization-on-dirac-3.html",
                      APPS / "images" / "portfolio-optimization-on-dirac-3"),
        "qci-applications-risk-based-uas-trajectory-optimization":
            page_with(APPS / "risk-based-uas-trajectory-optimization.html",
                      APPS / "images" / "risk-based-uas-trajectory-optimization"),
        "quantumcomputinginc-nd-fraud-detection-using-qci-s":
            page_with(REFS / "2026_QC-6_quantumcomputinginc_Fraud-Detection-using-QCi-s-Dirac-3.html",
                      REFS / "images" / "2026_QC-6_quantumcomputinginc_Fraud-Detection-using-QCi-s-Dirac-3"),
        "qci-package-eqc-direct": [("page", str(p)) for p in package_pages("eqc-direct-software-package")],
        "qci-package-qci-client": [("page", str(p)) for p in package_pages("qci-client-software-package")],
        "qci-package-eqc-models": [("member", f"{eqc_models}::eqc_models-0.21.0/{m}") for m in members],
        # F163, taken into Sprint 20 by the team lead 2026-12-04: the 61st paper.
        "mancilla-2026-bar-quantum-credit-models-substack":
            page_with(MANCILLA / "page.html", MANCILLA / "images"),
    }


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def member_bytes(spec: str) -> bytes:
    archive, member = spec.split("::", 1)
    with tarfile.open(archive, "r:gz") as tar:
        f = tar.extractfile(member)
        if f is None:
            raise FileNotFoundError(f"{member} is not a file in {archive}")
        return f.read()


def source_bytes(kind: str, spec: str) -> bytes:
    return member_bytes(spec) if kind == "member" else Path(spec).read_bytes()


def part_text(kind: str, spec: str) -> str:
    if kind == "member":
        return member_bytes(spec).decode("utf-8", errors="replace")
    if kind == "page":
        return html_text(spec)
    if kind == "image":
        from store.ocr import image_text
        return "OCR: " + image_text(spec).pages[1]
    from store.ocr import ocr_pages, page_texts  # a PDF: the text layer page by page, then each thin page's OCR
    name = Path(spec).name
    ocr = ocr_pages(spec).pages
    return "\n".join(f"--- {name} p.{n} ---\n{t}" + (f"\n|| OCR: {ocr[n]}" if n in ocr else "")
                     for n, t in enumerate(page_texts(spec), 1))


def bundle(record_id: str, parts: list[tuple[str, str]], text_of=part_text, bytes_of=source_bytes) -> str:
    """The bundle's text: a header naming the builder and every source with its SHA-256, then each part."""
    if not parts:
        raise ValueError(f"{record_id}: no sources")
    head = [f"# Bundle of {record_id}", "",
            f"Built by `{BUILDER}` (Sprint 20 Task A, INTAKE_WORKFLOW.md section 85). Each part below is the text of",
            "one source, in this order. An image's part is its OCR text; the image itself is read with the Read tool.",
            "", "Sources:", ""]
    body = []
    for i, (kind, spec) in enumerate(parts, 1):
        digest = sha256(bytes_of(kind, spec))
        head.append(f"{i}. {kind}: {spec} (SHA-256 {digest})")
        body += ["", f"=== PART {i}: {kind}: {Path(spec.split('::')[-1]).name} ===", "", text_of(kind, spec)]
    # One line ending: a PDF's text layer can hold a bare "\r", which a text-mode read turns into "\n", so a
    # written bundle would never read back as the text built (found 2026-12-04 on the portfolio case study).
    return "\n".join(head + body).replace("\r\n", "\n").replace("\r", "\n") + "\n"


def write_once(path: Path, text: str) -> str:
    """'written', 'unchanged', or a refusal (ValueError) when a bundle already written differs."""
    if path.exists():
        if path.read_text(encoding="utf-8") == text:
            return "unchanged"
        raise ValueError(f"{path} exists with other text; a read may quote it, so it is never rewritten "
                         "(a changed source is new evidence: decide it, then remove the old bundle by hand)")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return "written"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    write = "--write" in args
    for rid, parts in sources().items():
        missing = [s for k, s in parts if k != "member" and not Path(s).is_file()]
        if missing:
            raise FileNotFoundError(f"{rid}: sources missing: {missing}")
        text = bundle(rid, parts)
        path = OUT / f"{rid}.md"
        state = write_once(path, text) if write else ("exists" if path.exists() else "would write")
        print(f"{rid}: {len(parts)} sources, {len(text):,} characters: {state} {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
