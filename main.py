#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the agent and the
make.fun judge AI to /output/entry.txt.

The entry: "the judge is typing..." -- the dread of watching the judge's
typing indicator, rendered as the chat's own name. It is specific to this
exact chat (the judge AI), lands on the first read, sounds like a name
someone would actually set, and is not a stock AI gag.

Deterministic: the same single line on every run. No randomness, no
network, no clock, no environment dependence. Python 3 standard library
only.
"""

import os

ENTRY = "the judge is typing\u2026"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
