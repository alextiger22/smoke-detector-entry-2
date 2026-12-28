#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry for make.fun.

Prints the one-line review and writes it to /output/entry.txt.
"""

import os

LINE = "Soup should not need ventilation. This tomato soup boiled dry, caramelised into jam, then became a candle the chef tried to serve with bread."


def main():
    # Gate: /output/entry.txt must be UTF-8, 1-180 chars, not only whitespace.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
