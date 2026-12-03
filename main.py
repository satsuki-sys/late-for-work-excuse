#!/usr/bin/env python3
"""One line, 120 characters at most: the funniest excuse for being late to work.

Writes the entry line to /output/entry.txt (creating /output if needed).
Stdlib only, no network, deterministic.
"""

import os

LINE = "Sorry I'm late — my dog swallowed my house key, and the vet said the only way out was the scenic route."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
