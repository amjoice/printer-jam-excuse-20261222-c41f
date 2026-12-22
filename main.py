"""One-line printer excuse entry.

Writes exactly one line of English (157 characters), in the printer's
own first-person voice, to /output/entry.txt.
"""

import os

LINE = (
    "At 5:47 a.m. I jammed again and folded page 2 of your boarding pass "
    "into an accordion: you only visit me barefoot, whispering 'please,' "
    "like I owe you money."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
