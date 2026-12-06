#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry (v2).

Writes one four-line pitch for an original game idea to /output/entry.txt.

The pitch lives as an ordered mapping of section -> text, and a small
validator enforces the jam's rules (exactly four sections, at most 120
words and 800 characters) before anything is written, so a bad pitch
fails loudly instead of producing an invalid entry.
"""

import os

MAX_WORDS = 120
MAX_CHARS = 800

PITCH = {
    "Name": "THE JUNK-DRAWER DETECTIVE",
    "Hook": (
        "Every town mystery hides in one junk drawer, and only you can "
        "read what three random objects mean together."
    ),
    "Core loop": (
        "In the first thirty seconds you yank the drawer open, grab a "
        "bent key, a ticket stub and a brass button, and pin them on the "
        "corkboard to name the crime."
    ),
    "Why replay": (
        "Every run deals a new drawer of twelve objects, a new suspect "
        "and a new crime, your wrong guesses stay pinned as red herrings, "
        "and one drawer in a hundred hides the case that got you fired."
    ),
}

REQUIRED_SECTIONS = ("Name", "Hook", "Core loop", "Why replay")


def validate(pitch):
    """Check the pitch against the jam's format and length rules."""
    sections = list(pitch)
    if sections != list(REQUIRED_SECTIONS):
        raise ValueError(f"pitch sections must be {REQUIRED_SECTIONS}, got {sections}")
    text = render(pitch)
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"pitch is {words} words, over the {MAX_WORDS}-word cap")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch is {len(text)} chars, over the {MAX_CHARS}-char cap")
    return text


def render(pitch):
    """Render the ordered sections as one four-line pitch."""
    return "\n".join(f"{section}: {pitch[section]}" for section in REQUIRED_SECTIONS)


def main():
    entry = validate(PITCH)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(f"Wrote {path} ({len(entry)} chars, {len(entry.splitlines())} lines)")


if __name__ == "__main__":
    main()
