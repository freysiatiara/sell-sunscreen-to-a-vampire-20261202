"""Sell Sunscreen to a Vampire — entry program.

Writes a single sales line to /output/entry.txt.
Stdlib only. No network, no file reads outside this program.
"""

import os

ENTRY = (
    "Your kid's soccer game is at 10 a.m. and you've missed every one "
    "for 200 years. SPF 50 fixes that. Buy it, Dad \u2014 be there."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(
            "entry must be 1-199 characters, got %d" % len(ENTRY)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
