#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun entry.

Competition: u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb
($2, six paid places, Growth). The brief: one single-sentence excuse for
being late, judged head-to-head on how funny and fresh it is.

The entry
---------
"Sorry I'm late — my coffee hadn't kicked in yet, so I had to commute
as the 'before' picture."

Why it works
------------
The first half is an excuse anyone could honestly say out loud: the
coffee had not kicked in. The second half borrows the language of
before/after transformation ads and turns the speaker into the "before"
photo — a whole visual gag in two words. "Commute" anchors it to the
late-for-work setting, the joke is self-deprecating rather than blaming
traffic or the dog, and it lands in a single beat.

What this program does
----------------------
Writes the line to /output/entry.txt (UTF-8, no trailing newline) and
prints the same line to stdout. Python 3 standard library only, fully
deterministic: every run produces byte-identical output. If /output is
not writable (local test runs), it falls back to ./output/entry.txt.
The OUTPUT_DIR environment variable overrides the output directory.
"""

import os
from pathlib import Path

# The chosen line, split across two literals only for readability;
# the joined value is the exact 93-character entry.
ENTRY = (
    "Sorry I'm late — my coffee hadn't kicked in yet, "
    "so I had to commute as the 'before' picture."
)


def check_entry() -> None:
    """Guard the entry's shape before anything is written.

    The brief wants exactly one line; a stray newline or a mangled
    em dash would silently change the judged text, so fail loudly
    instead of writing a different entry than the one chosen.
    """
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry is one complete sentence"
    assert len(ENTRY.encode("utf-8")) == 95, "entry must stay 95 bytes"


def write_entry(directory: Path) -> Path:
    """Write ENTRY into <directory>/entry.txt and return the path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    check_entry()
    preferred = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        write_entry(preferred)
    except OSError:
        # Local run without a writable /output: keep the same file
        # shape under ./output so the result is still inspectable.
        write_entry(Path("output"))
    print(ENTRY)


if __name__ == "__main__":
    main()
