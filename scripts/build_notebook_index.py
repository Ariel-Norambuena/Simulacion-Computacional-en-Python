"""Build docs/notebook-index.md from notebooks on disk."""

from __future__ import annotations

import json
import os
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODIGOS = ROOT / "Codigos"
OUTPUT = ROOT / "docs" / "notebook-index.md"


def title_from_notebook(path: Path) -> str:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "markdown":
            continue
        source = "".join(cell.get("source", []))
        for line in source.splitlines():
            if line.startswith("# "):
                return line.removeprefix("# ").strip()
    return path.stem.replace("_", " ")


def main() -> int:
    notebooks_by_module: defaultdict[str, list[Path]] = defaultdict(list)
    for notebook in sorted(CODIGOS.rglob("*.ipynb")):
        if ".ipynb_checkpoints" in notebook.parts:
            continue
        module = notebook.relative_to(CODIGOS).parts[0]
        notebooks_by_module[module].append(notebook)

    lines = [
        "# Indice de notebooks",
        "",
        "Indice generado desde `Codigos/`.",
        "",
    ]
    for module, notebooks in sorted(notebooks_by_module.items()):
        lines.extend([f"## {module}", "", "| Notebook | Titulo detectado |", "| --- | --- |"])
        for notebook in notebooks:
            rel = Path(os.path.relpath(notebook, OUTPUT.parent)).as_posix()
            lines.append(f"| [{notebook.stem}](<{rel}>) | {title_from_notebook(notebook)} |")
        lines.append("")

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
