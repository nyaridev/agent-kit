#!/usr/bin/env python3
"""Run the contrast checks with python -B scripts/selftest.py."""

import math
import sys

sys.dont_write_bytecode = True
from contrast import contrast, threshold


def main():
    failures = []
    pairs = [
        ("#fff", "000000", 21),
        ("#AbC", "aabbcc", 1),
        ("000", "F00", 5.252),
        ("00ff00", "000", 15.304),
        ("000", "0000ff", 2.444),
        ("0a0a0a", "000", 1.0607053967),
        ("fff", "777", 4.4780894536),
    ]
    for bg, fg, expected in pairs:
        if not math.isclose(contrast(bg, fg), expected):
            failures.append(f"{fg} on {bg} expected {expected}")

    limits = [(4.5, "meets 4.5 and 3"), (4.49999, "meets 3 only"),
              (3, "meets 3 only"), (2.99999, "below 3")]
    for ratio, expected in limits:
        if threshold(ratio) != expected:
            failures.append(f"{ratio} expected {expected}")

    invalid = ["#0008", "#ffffff00", "##abc", "GGG", "red"]
    for color in invalid:
        try:
            contrast("fff", color)
        except ValueError:
            continue
        failures.append(f"accepted invalid color {color}")

    for message in failures:
        print(f"FAIL {message}")
    count = len(pairs) + len(limits) + len(invalid)
    print(f"selftest: {count - len(failures)}/{count} checks passed")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
