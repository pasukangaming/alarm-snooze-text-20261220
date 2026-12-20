#!/usr/bin/env python3
"""Emit the alarm clock's text after the fifth snooze.

The gate for this bounty accepts one UTF-8 line of 1..139 characters
in /output/entry.txt and rejects anything blank. The joke lives in a
single constant below; everything else is a guard rail so a careless
future edit fails here instead of in front of the judge.
"""

import os
import sys
from pathlib import Path

# Gate ceiling from the competition rules: under 140 characters.
LIMIT = 139

# The clock has watched four snoozes go by. On the fifth it stops
# ringing and starts lying to the calendar on its owner's behalf,
# while the blanket pleads innocent to the whole arrangement.
TEXT = (
    "Fifth snooze. I've told your 9 a.m. meeting you're 'on your way' "
    "and your blanket says it never agreed to this hostage situation."
)


def check(text):
    """Raise ValueError unless *text* is exactly one gate-legal line."""
    if not isinstance(text, str):
        raise ValueError("the entry has to be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("the entry has to stay on one line")
    if not text.strip():
        raise ValueError("the entry cannot be blank")
    if text != text.strip():
        raise ValueError("no padding around the entry")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters is over the {LIMIT} limit")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("control characters do not belong in a text message")
    text.encode("utf-8")  # blow up here, not in the grader, if unencodable
    return text


def destination(argv):
    """Pick where to write: an explicit path, $OUTPUT_FILE, /output."""
    if len(argv) > 1:
        return Path(argv[1])
    env = os.environ.get("OUTPUT_FILE")
    if env:
        return Path(env)
    graded = Path("/output/entry.txt")
    try:
        graded.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        # A plain checkout with no writable /output: keep it local.
        return Path("output/entry.txt")
    return graded


def main(argv):
    line = check(TEXT)
    target = destination(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"alarm text written: {len(line)}/{LIMIT} chars -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
