#!/usr/bin/env python3
"""The Funniest Excuse You Overslept entry.

The dream meeting ran long, and someone had to take notes.
"""

import os

ENTRY = (
    "I didn't oversleep; my dreams had a meeting that ran long, "
    "and I was the only one taking notes."
)

# The sealed gate accepts at most 120 characters.
LIMIT = 120


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the excuse must stay on one line"
    assert "oversleep" in entry, "the excuse must name the oversleeping it denies"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters")


if __name__ == "__main__":
    main()
