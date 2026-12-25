#!/usr/bin/env python3
"""Compare opaque sRGB colors with one background using WCAG relative luminance."""

import argparse
import re


def luminance(color):
    if not re.fullmatch(r"#?(?:[a-fA-F0-9]{3}|[a-fA-F0-9]{6})", color):
        raise ValueError(f"Expected opaque RGB or RRGGBB hex, got {color!r}")
    digits = color.lstrip("#")
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    channels = [v / 255 for v in bytes.fromhex(digits)]
    r, g, b = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(background, foreground):
    dark, light = sorted((luminance(background), luminance(foreground)))
    return (light + 0.05) / (dark + 0.05)


def threshold(ratio):
    # Decide before rounding. A displayed 4.50 can fall just short of 4.5.
    if ratio >= 4.5:
        return "meets 4.5 and 3"
    if ratio >= 3:
        return "meets 3 only"
    return "below 3"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("background")
    parser.add_argument("foreground", nargs="+")
    args = parser.parse_args()
    try:
        for color in args.foreground:
            ratio = contrast(args.background, color)
            print(f"{color} on {args.background}  {ratio:.4f}:1  {threshold(ratio)}")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
