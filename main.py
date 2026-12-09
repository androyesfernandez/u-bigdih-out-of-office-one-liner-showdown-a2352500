#!/usr/bin/env python3
# Out-of-Office One-Liner Showdown
# Entry: a program that writes one short out-of-office line to /output/entry.txt.
# The line is a single sentence a person would actually set as an auto-reply:
# away until Friday, with the cat in charge of the inbox.
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
"""

import os

LINE = "Out of office until Friday. My cat runs my inbox now; she has already approved three budgets and declined a meeting."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
