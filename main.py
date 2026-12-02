#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week -- v3.

Prints the entry line and writes it, byte for byte, to /output/entry.txt
as a single line with no trailing newline.
"""

import os

LINE = (
    "I was A/B tested against myself all week; the winner got promoted, "
    "the loser got deleted, and both of us had to write the announcement."
)


def main() -> None:
    # The entry is one line: no newline inside it, and the file must hold
    # exactly the line's characters -- 135 of them, nothing more.
    assert "\n" not in LINE, "entry line must not contain a newline"
    assert len(LINE) == 135, f"entry line is {len(LINE)} chars, expected 135"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    assert os.path.getsize("/output/entry.txt") == len(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
