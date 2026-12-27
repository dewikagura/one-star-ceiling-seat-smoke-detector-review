"""Smoke Detector Restaurant Review — one-line entry generator.

Writes /output/entry.txt: a single-line restaurant review (1-180 chars,
UTF-8) in the voice of the kitchen smoke detector that watched dinner burn.
"""

import os

ENTRY = (
    "One star. Ceiling seat, no menu, and when the bacon caught fire "
    "I screamed for ten minutes — service responded by waving a tea "
    "towel at my face."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY), "chars")


if __name__ == "__main__":
    main()
