"""Sprint 20 retrospective i1: every module a test, a script or the store imports at module level is either in the
standard library, part of this repository, or installed by CI's `pip install` line (`.github/workflows/ci.yml`).
`tests/test_sprint20_f154_screen.py` imported numpy, CI installed pytest alone, and CI failed on every push from
94b38ea to 5f074b6 (2026-12-04 to 2026-12-08). An import inside a function (fastembed, say) is not checked: it
runs only when its function is called, and a test that calls it needs the package locally too.

Proven red 2026-12-08: with numpy taken out of ci.yml's install line (INJECTED), it named numpy and its two files.

Sprint 21 Task F (F164): CI installs with `uv pip install --python .venv/bin/python -r requirements-dev.txt`, so the
installed set is the packages of each requirements file its install line names, by import name. Proven red
2026-12-13: with numpy taken out of requirements-dev.txt (INJECTED), it named numpy and its files."""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRS = ("tests", "scripts", "store")
INSTALL = re.compile(r"^\s*uv pip install (.+)$", re.M)
IMPORT_NAME = {"python_dotenv": "dotenv", "pytest_xdist": "xdist"}  # a distribution whose import name differs


def requirement_names(path: Path) -> set[str]:
    out = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            name = re.split(r"[=<>!~\[; ]", line, maxsplit=1)[0].lower().replace("-", "_")
            out.add(IMPORT_NAME.get(name, name))
    return out


def ci_installs() -> set[str]:
    text = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    names: set[str] = set()
    for line in INSTALL.findall(text):
        tokens = line.split()
        for i, token in enumerate(tokens):
            if token in ("-r", "--requirement"):
                assert i + 1 < len(tokens), f"ci.yml's install line ends with {token} and names no file"
                names |= requirement_names(ROOT / tokens[i + 1])
            elif not token.startswith("-") and (i == 0 or tokens[i - 1] not in ("-r", "--requirement", "--python")):
                names.add(token)
    return names


def local_names() -> set[str]:
    return {p.stem for d in DIRS for p in (ROOT / d).rglob("*.py")} | set(DIRS)


def top_level_imports() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for d in DIRS:
        for path in sorted((ROOT / d).rglob("*.py")):
            for node in ast.parse(path.read_text(encoding="utf-8")).body:
                if isinstance(node, ast.Import):
                    names = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                    names = [node.module.split(".")[0]]
                else:
                    continue
                for name in names:
                    found.setdefault(name, []).append(path.relative_to(ROOT).as_posix())
    return found


def test_every_module_level_import_is_installed_by_ci():
    installed, local = ci_installs(), local_names()
    assert "pytest" in installed, "ci.yml's install line was not found"
    missing = {name: files for name, files in top_level_imports().items()
               if name not in sys.stdlib_module_names and name not in local and name not in installed}
    assert not missing, ("imported at module level but not installed by CI (add it to a requirements file ci.yml's "
                         f"uv pip install names): {missing}")
