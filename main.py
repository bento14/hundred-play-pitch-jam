#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Builds one pitch for an original game idea from its four labelled lines
(Name / Hook / Core loop / Why replay) and writes it to /output/entry.txt.

The pitch itself is data: each line is a (label, text) pair, so the entry
is assembled and checked (exactly four lines) rather than pasted as one
block. The written file is byte-identical to the single-block version.
"""

import os

PITCH_LINES = [
    ("Name", "FORTUNE'S FOLD"),
    (
        "Hook",
        "You write fortune cookies for a seaside town, and every fortune "
        "you fold comes true by sunset \u2014 typos included.",
    ),
    (
        "Core loop",
        "In the first thirty seconds you pick a customer, choose three "
        "words from the day's tray, and fold them into a cookie; then you "
        "watch through the shop window as the fortune ripples down the "
        "street.",
    ),
    (
        "Why replay",
        "Every run deals a new cast of twelve townsfolk with secret wishes "
        "and grudges, and the fortunes you wrote last run return as this "
        "run's rumors, so you keep folding to find the one fortune that "
        "grants the town's hidden wish.",
    ),
]


def build_entry(lines):
    """Assemble the four pitch lines, enforcing the jam's four-line rule."""
    if len(lines) != 4:
        raise ValueError(f"pitch must have exactly 4 lines, got {len(lines)}")
    entry = "\n".join(f"{label}: {text}" for label, text in lines)
    # The jam caps a pitch at 120 words / 800 characters: fail loudly
    # instead of writing an entry that breaks the rules.
    if len(entry.split()) > 120:
        raise ValueError(f"pitch is {len(entry.split())} words, over the 120-word cap")
    if len(entry) > 800:
        raise ValueError(f"pitch is {len(entry)} chars, over the 800-char cap")
    return entry


def main():
    entry = build_entry(PITCH_LINES)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"Wrote {path} ({len(entry)} chars, {len(entry.splitlines())} lines)")


if __name__ == "__main__":
    main()
