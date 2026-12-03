#!/usr/bin/env python3
"""Bitcoin price forecast for the close of Saturday 6 December 2026.

Writes the one-line forecast to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

FORECAST = (
    "Bitcoin closes 6 Dec at $55,200. "
    "Today's plunge to ~$51,000 was a quantum-headline panic: "
    "$2.27B of longs liquidated, 4h RSI 19. "
    "Leverage flushed, price mean-reverts to the broken "
    "$55,000\u2013$56,500 band, capped at $55,700. "
    "Wrong below a $50,800 close, which opens $49,665."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
