#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters) to entry.txt in the output
directory: argv[1] when given, otherwise /output. Deterministic,
standard library only, no network, no clock, no randomness.
"""

import os
import sys

ENTRY_TEXT = (
    "Sixty-hour weeks to afford a flat he's never in: rent paid, "
    "bowl full, lap empty \u2014 and somehow I'm the dependent."
)


def main() -> int:
    assert 1 <= len(ENTRY_TEXT) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "single line only"
    assert ENTRY_TEXT.strip(), "entry must not be only white space"
    assert ENTRY_TEXT == ENTRY_TEXT.strip(), "no leading/trailing white space"

    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write bytes explicitly so the UTF-8 em dash and the single
    # trailing newline are byte-identical on every platform.
    with open(path, "wb") as handle:
        handle.write((ENTRY_TEXT + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
