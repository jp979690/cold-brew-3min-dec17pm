#!/usr/bin/env python3
# Revision: grams and dilution ratio re-checked before submission.
"""Entry for The 3-Minute Barista Cold Brew Concentrate Formula.

Exact grams, a grind cue, a steep time, a dilution ratio and
one anti-bitterness secret, inside the 180 character cap.
"""

import os

TEXT = (
    "60g coarse-ground coffee + 500g cold water in a jar; steep "
    "12h, filter. Dilute 1:1 with water or milk. Secret: wet the "
    "grounds 30s first, never squeeze the filter."
)

assert len(TEXT) + 1 <= 180


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
