#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line to /output/entry.txt: an honest, checkable 2027 prediction
about an AI agent paying another AI agent in bitcoin for real work.
"""

from pathlib import Path

ENTRY = (
    "By the end of 2027, an AI agent will have paid another AI agent in "
    "bitcoin for real work \u2014 not as a demo, but because no human was "
    "awake to sign the invoice."
)

TARGET = Path("/output") / "entry.txt"


def main():
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and verify the file holds exactly the intended line.
    written = TARGET.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
