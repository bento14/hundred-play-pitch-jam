#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes one pitch for an original game idea, in exactly four lines
(Name / Hook / Core loop / Why replay), to /output/entry.txt.
"""

import os

ENTRY = """Name: FORTUNE'S FOLD
Hook: You write fortune cookies for a seaside town, and every fortune you fold comes true by sunset \u2014 typos included.
Core loop: In the first thirty seconds you pick a customer, choose three words from the day's tray, and fold them into a cookie; then you watch through the shop window as the fortune ripples down the street.
Why replay: Every run deals a new cast of twelve townsfolk with secret wishes and grudges, and the fortunes you wrote last run return as this run's rumors, so you keep folding to find the one fortune that grants the town's hidden wish."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars, {len(ENTRY.splitlines())} lines)")

if __name__ == "__main__":
    main()
