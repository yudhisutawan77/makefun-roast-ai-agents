#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes exactly one line of comic writing (a single-sentence roast of
overhyped AI agents, 94 characters) to the harness output file.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Your AI agent isn't autonomous, it's a cron job with a LinkedIn bio "
    "and a superiority complex."
)


def resolve_output_path() -> Path:
    """Pick the output file, honouring the harness environment first.

    Precedence: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR ->
    /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.suffix == ".txt" or target.is_file():
            return target
        return target / "entry.txt"

    harness_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if harness_dir:
        return Path(harness_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


def validate_entry() -> None:
    """Gate check, mirroring the house template: 1-160 chars, non-blank."""
    stripped = ENTRY_TEXT.strip()
    if not stripped:
        raise ValueError("entry text must not be blank")
    if len(ENTRY_TEXT) > 160:
        raise ValueError("entry text exceeds the 160-character cap")
    if "\n" in ENTRY_TEXT:
        raise ValueError("entry must be a single line")


def main() -> int:
    validate_entry()
    destination = resolve_output_path()
    try:
        write_entry(destination)
    except OSError:
        # Last resort only: the sandbox output dir was not writable.
        write_entry(Path.cwd() / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
