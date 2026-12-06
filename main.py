"""Departure Board at 23:51.

Writes the single entry line for the make.fun "Vibe Check" bounty to
``entry.txt`` inside the output directory. The grader mounts that
directory at ``/output``; ``OUTPUT_DIR`` overrides it for local runs.
Standard library only, no network, deterministic output.
"""

import os
from pathlib import Path

# One sentence, 180 characters: inside the gate's 1-199 character limit.
LINE = (
    "Our codebase gives off the vibe of a departure board at 23:51: "
    "200 tiny main.py files boarding at once, three badges on every "
    "gate, and one exhausted validator waving them through."
)


def main() -> None:
    """Validate the line against the gate, then write it verbatim."""
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry line is {len(LINE)} characters, gate allows 1-199")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")

    # An empty OUTPUT_DIR counts as unset, so local shells cannot
    # accidentally redirect the entry into the working directory.
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write the line exactly as judged: no trailing newline, so the file
    # holds precisely the 180 characters above on every run.
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
