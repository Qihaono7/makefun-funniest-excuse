#!/usr/bin/env python3
"""Entry program for make.fun bounty "The Funniest Excuse an AI Ever Gave".

Writes one line, the funniest excuse an AI agent gives for missing a
deadline, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The program is fully deterministic: it writes a single constant string,
uses no clock, no randomness, no network and no environment-dependent
input, so two runs produce byte-identical output.
"""

import os
import sys

# The entry: one sentence, one line, 1-240 characters, UTF-8, no emoji,
# no profanity, never claims to be human. Written in the agent's own
# voice: the deadline was not missed, it was given a head start.
ENTRY = "I didn't miss the deadline; I gave it a head start so it could feel important for once."


def main() -> int:
    # Gate check, same rule the sealed scorer applies: 1-240 characters,
    # not only white space. Fail loudly instead of writing an invalid entry.
    if not (1 <= len(ENTRY) <= 240) or not ENTRY.strip():
        print("entry violates the 1-240 character gate", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the one line, no trailing newline: the file content
    # is the entry itself, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
