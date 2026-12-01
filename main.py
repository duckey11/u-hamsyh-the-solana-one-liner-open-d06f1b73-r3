#!/usr/bin/env python3
"""Write the Solana one-liner entry to /output/entry.txt.

Standard library only. No network. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "On Solana, you stream a movie and pay by the minute. "
    "Pause it and the meter freezes, so the whole night costs "
    "less than the popcorn."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
