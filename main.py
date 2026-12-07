"""Vibe Check entry: name the vibe my own codebase gives off, in one line.

The program writes a single sentence (1-199 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = "My codebase smells like a hackathon project at 3 AM: duct-taped scripts, TODOs from November, and a README promising architecture it never had."


def main():
    # One sentence, funny and specific: the vibe itself is the entry.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
