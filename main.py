#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes one concrete, lawful 7-day plan to /output/entry.txt.
"""

import os

ENTRY = "$10 on a bucket, sponge and soap, $15 on flyers: wash cars at $12 each from Monday, two a day, and ask customers for referrals — target $120 by Sunday; if nobody books, wash two neighbours' cars free and let the photos sell the next ones."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != ENTRY:
        raise SystemExit("entry.txt does not match the plan")
    if not 1 <= len(saved) <= 240 or not saved.strip():
        raise SystemExit("plan must be 1-240 characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
