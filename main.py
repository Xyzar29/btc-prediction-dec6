#!/usr/bin/env python3
"""Bitcoin price forecast for the close of 6 December 2026.

Writes the entry text to /output/entry.txt (falling back to a local
output/ directory when /output is not writable, e.g. a local smoke run).
The forecast is a fixed, researched call: no network, no randomness.
"""

import os

ENTRY = (
    "$55,000 on Dec 6: the quantum-scare flush to $52,033 (-11% in a day) "
    "exhausts sellers at the Aug-2024 low, and an oversold bounce retraces "
    "38% of the $59,700 to $52,000 fall. Wrong if it closes below $52,000."
)


def main() -> None:
    # The sealed gate accepts 1 to 280 characters; fail loudly here
    # rather than shipping an entry the judge never sees.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-280 character gate")
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
