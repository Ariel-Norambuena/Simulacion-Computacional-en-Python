"""Validate the structure of course notebooks without executing them."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LARGE_NOTEBOOK_BYTES = 5_000_000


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


def first_markdown_heading(cells: list[dict]) -> str | None:
    for cell in cells:
        if cell.get("cell_type") != "markdown":
            continue
        source = "".join(cell.get("source", []))
        for line in source.splitlines():
            if line.startswith("# "):
                return line.removeprefix("# ").strip()
    return None


def validate_notebook(path: Path, *, strict_outputs: bool) -> list[str]:
    messages: list[str] = []
    try:
        notebook = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"error: invalid JSON: {exc}"]

    cells = notebook.get("cells")
    if not isinstance(cells, list) or not cells:
        messages.append("error: notebook has no cells")
        return messages

    if first_markdown_heading(cells) is None:
        messages.append("warning: missing top-level markdown heading")

    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    output_count = sum(len(cell.get("outputs", [])) for cell in code_cells)
    if strict_outputs and output_count:
        messages.append(f"error: contains {output_count} stored outputs")

    if path.stat().st_size > LARGE_NOTEBOOK_BYTES:
        size_mb = path.stat().st_size / 1_000_000
        messages.append(f"warning: large notebook ({size_mb:.1f} MB); consider stripping outputs")

    return messages


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, default=[ROOT / "Codigos"])
    parser.add_argument(
        "--strict-outputs",
        action="store_true",
        help="fail when notebooks contain stored cell outputs",
    )
    args = parser.parse_args()

    notebooks = iter_notebooks(args.paths)
    if not notebooks:
        print("No notebooks found.", file=sys.stderr)
        return 1

    failed = False
    for notebook in notebooks:
        messages = validate_notebook(notebook, strict_outputs=args.strict_outputs)
        if messages:
            failed = failed or any(message.startswith("error:") for message in messages)
            rel = notebook.relative_to(ROOT)
            for message in messages:
                print(f"{rel}: {message}")

    print(f"Checked {len(notebooks)} notebooks.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
