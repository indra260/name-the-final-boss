#!/usr/bin/env python3
"""Name the Final Boss — make.fun entry.

Writes a single original name for a video game's final boss to
/output/entry.txt — the name alone, nothing else. Python 3 standard
library only; deterministic: no network, no randomness, no environment
reads — byte-identical on every run. The name is 18 characters and
three words, inside the competition gate of 1 to 60 characters.
"""

import os

ENTRY = "Vexhar, the Unmade"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
