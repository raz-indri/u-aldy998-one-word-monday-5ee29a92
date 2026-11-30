#!/usr/bin/env python3
"""One Word Monday: exactly one word that sums up Monday.

The word is "again" -- Monday is the week starting over, the same
alarm, the same inbox, the same commute, all over again.
"""
import os

WORD = "again"  # one word, 5 chars: Monday, all over again.


def main():
    os.makedirs("/output", exist_ok=True)
    # Write exactly the word and nothing else -- no newline, no spaces.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
