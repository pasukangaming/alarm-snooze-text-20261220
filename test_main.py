#!/usr/bin/env python3
"""Gate checks for the fifth-snooze alarm text.

Run with: python3 test_main.py
Covers the happy path (the shipped line is legal) and the ways a
line could break the 1..139 character, single-line, non-blank gate.
"""

import tempfile
from pathlib import Path

import main


def expect_rejected(bad, why):
    try:
        main.check(bad)
    except ValueError:
        return
    raise AssertionError(f"check() accepted {why}: {bad!r}")


def run():
    line = main.check(main.TEXT)
    assert 1 <= len(line) <= 139, len(line)
    assert "snooze" in line.lower(), "the fifth snooze should be named"
    assert "\n" not in line and "\r" not in line

    expect_rejected("", "an empty entry")
    expect_rejected("   ", "a whitespace-only entry")
    expect_rejected("two\nlines", "a two-line entry")
    expect_rejected("x" * 140, "a 140-character entry")
    expect_rejected(" padded ", "a padded entry")
    expect_rejected("tab\tinside", "an entry with a control character")

    # End to end: main() writes the line, newline-terminated, as UTF-8.
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "entry.txt"
        assert main.main(["main.py", str(out)]) == 0
        written = out.read_text(encoding="utf-8")
        assert written == line + "\n", repr(written)
        assert 1 <= len(written.strip()) <= 139

    print(f"ok: {len(line)}/139 characters, one line, gate rules pass")


if __name__ == "__main__":
    run()
