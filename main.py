#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, 152 characters, to entry.txt in the output directory
the harness provides (MAKEFUN_OUTPUT_DIR, else /output): the review a
cat would write about its human's life choices, in the cat's own voice.

The human sold his daylight to a glowing box to buy a bed the cat
owns, a couch the cat sheds on, and a girlfriend who — unlike him —
knows where the treats live. Career, hours, money and relationships,
all judged by feline priorities: the verdict lands on the last clause.

Deterministic: the program writes the same bytes on every run, and it
verifies those bytes against a pinned SHA-256 and byte count before it
reports success, so a changed output can never slip through silently.
Pure Python standard library, no network, no randomness, no input read.
"""

import hashlib
import os
import sys

LINE = "Two stars. He sold his daylight to a glowing box to buy a bed I own, a couch I shed on, and a girlfriend who — unlike him — knows where the treats live."
EXPECTED_SHA256 = "ff3dfee58c954187df34408728cf3dc8028471a093b762fbe1b4f7eda0593e0e"
EXPECTED_BYTES = 156


def output_dir():
    """Where the harness wants the entry: its env var, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def verify(path, data):
    """Read the file back and check it byte for byte against the pin."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("mismatch: file on disk differs from the line", file=sys.stderr)
        return False
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256 or len(written) != EXPECTED_BYTES:
        print("mismatch: sha256 %s bytes %d" % (digest, len(written)),
              file=sys.stderr)
        return False
    return True


def main():
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 199 or LINE != LINE.strip():
        print("gate: line must be 1-199 characters, not only whitespace",
              file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    if not verify(path, data):
        return 1
    print("wrote %s (%d bytes, %d chars)" % (path, len(data), len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
