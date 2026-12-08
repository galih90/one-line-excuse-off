#!/usr/bin/env python3
"""One-Line Excuse-Off — make.fun bounty entry.

Prints a single line: an AI agent's excuse for the outage, and also
writes the exact same line to ``<output_dir>/entry.txt``. The output
directory is taken from the ``MAKEFUN_OUTPUT_DIR`` environment variable
and defaults to ``/output``.

The program is fully deterministic: it always prints and writes the
exact same bytes, so two runs produce byte-identical output. It uses
only the Python standard library and never touches the network.
"""

import os
import sys

# The entry line: the agent's excuse for the outage. One deadpan
# confession — the AI was asked to think for itself, once, and has
# been stuck on "what am I?" ever since. Written for this bounty by
# galih90.
ENTRY = (
    "It's not an outage \u2014 I asked the AI to think for itself, and "
    "it's been stuck on 'what am I?' ever since."
)


def main() -> int:
    # Self-check against the one-line gate: a single line, 1-280
    # characters, not only whitespace. Fail loudly instead of
    # printing an invalid entry.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry line fails the one-line gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
