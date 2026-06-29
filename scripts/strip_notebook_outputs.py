"""Strip execution counts and stored outputs from Jupyter notebooks."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def iter_notebooks(paths: list[Path]) -> list[Path]:
    notebooks: list[Path] = []
    for path in paths:
        resolved = path if path.is_absolute() else ROOT / path
        if resolved.is_dir():
            notebooks.extend(resolved.rglob("*.ipynb"))
        elif resolved.suffix == ".ipynb":
            notebooks.append(resolved)
    return sorted(
        {
            notebook
            for notebook in notebooks
            if ".ipynb_checkpoints" not in notebook.parts
        }
    )


def strip_outputs(notebook: dict[str, Any]) -> bool:
    changed = False
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        if cell.get("outputs"):
            cell["outputs"] = []
            changed = True
        if cell.get("execution_count") is not None:
            cell["execution_count"] = None
            changed = True
    metadata = notebook.get("metadata", {})
    if isinstance(metadata, dict) and "widgets" in metadata:
        metadata.pop("widgets")
        changed = True
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, default=[ROOT / "Codigos"])
    parser.add_argument("--check", action="store_true", help="report files that would change")
    args = parser.parse_args()

    changed_paths: list[Path] = []
    for notebook_path in iter_notebooks(args.paths):
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        if strip_outputs(notebook):
            changed_paths.append(notebook_path)
            if not args.check:
                notebook_path.write_text(
                    json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
                    encoding="utf-8",
                )

    for path in changed_paths:
        print(path.relative_to(ROOT))

    if args.check and changed_paths:
        return 1
    print(f"{'Would strip' if args.check else 'Stripped'} {len(changed_paths)} notebooks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
