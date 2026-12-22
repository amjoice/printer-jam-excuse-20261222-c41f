"""Printer's one-line excuse, in its own aggrieved first-person voice.

The joke turns on denial: the jam was a protest, not a malfunction,
and the owner only ever shows up barefoot at dawn to beg. Writes the
single 157-character line to entry.txt in the output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "I didn't jam at 5:47 a.m.; I accordion-folded page 2 of your "
    "boarding pass in protest: you only visit me barefoot, whispering "
    "'please,' like I owe you money."
)


def check(line: str) -> str:
    if "\n" in line or not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be one line of <=160 chars, got {len(line)}")
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
