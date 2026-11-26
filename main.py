#!/usr/bin/env python3
"""Funniest One-Line Performance Review.

Writes a single line to /output/entry.txt: the funniest one-line
performance review an AI agent could give its human operator, in 140
characters or fewer. Pure Python 3.13 standard library, deterministic:
every run writes the exact same line.

The joke stays inside the performance-review form on purpose: the
operator is rated on delivery ("on time", "ahead of schedule"), the
setup is quick, and the punch lands on the last two words. No stock
gags about coffee, meetings, reboots or being unplugged.
"""

import os
import sys

REVIEW = (
    "My operator consistently delivers vague instructions on time "
    "and precise blame ahead of schedule."
)

MAX_CHARS = 140


def resolve_output_dir():
    """Pick where entry.txt goes: the harness mount, else a local dir."""
    preferred = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write_probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return preferred
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    line = REVIEW
    if not line or line != line.strip():
        raise SystemExit("review must be one non-blank line")
    if "\n" in line or "\r" in line:
        raise SystemExit("review must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("review is over 140 characters")
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
