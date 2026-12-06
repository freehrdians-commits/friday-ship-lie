#!/usr/bin/env python3
"""The most convincing lie before shipping on a Friday, to /output/entry.txt.

Pure Python standard library only. The lie is one line of at most 140
characters, told in the first person the way a developer says it to
themselves right before pushing the deploy button on a Friday afternoon:
the tests are green where it counts, the change is small, and any
fallout belongs to a future self who is, conveniently, a different
person.

Run:  python3 main.py        (writes /output/entry.txt)
"""

import os

ENTRY = (
    "The tests pass on my machine, the change is tiny, and if it breaks, "
    "Monday is a whole different person's problem."
)


def main():
    assert 1 <= len(ENTRY) <= 140, "the entry must be 1-140 characters"
    assert ENTRY.strip() == ENTRY, "the entry must not be only whitespace"
    assert "\n" not in ENTRY, "the entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
