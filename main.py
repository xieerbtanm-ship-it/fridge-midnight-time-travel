#!/usr/bin/env python3
"""Entry generator for the make.fun one-line bounty.

When executed, this script writes a single-sentence entry to a text
file. By default the destination is ``/output/entry.txt``; a different
path may be supplied as the first command-line argument, which is
handy for local testing.
"""

import sys
from pathlib import Path

ENTRY = (
    "Opening the fridge at midnight is time travel: the top shelf is "
    "Tuesday's dinner, the middle shelf is last month's good intentions, "
    "and the crisper is a civilization that collapsed before I could "
    "shut the door."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def write_entry(destination):
    """Write ENTRY plus a trailing newline to *destination* as UTF-8."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def main(argv=None):
    """Parse arguments, write the entry, and report what happened.

    Accepts zero arguments (default output path) or one argument
    (custom output path). Extra arguments are rejected with a usage
    message instead of being silently ignored, so a typo on the
    command line cannot quietly write to the wrong place.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) > 1:
        print("Usage: python3 main.py [output_path]", file=sys.stderr)
        return 2
    destination = args[0] if args else DEFAULT_OUTPUT
    try:
        written = write_entry(destination)
    except OSError as exc:
        print(f"Could not write entry to {destination}: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
