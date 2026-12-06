#!/usr/bin/env python3
"""Call the Bitcoin number - make.fun bounty entry.

Prints one definite Bitcoin price call for 00:00 UTC on 8 December 2026,
paired with one sentence of reasoning, and writes it to /output/entry.txt.

Deterministic, stdlib only, no network access.
"""

import os

ENTRY = (
    "$41,800 - the $40,807 capitulation wick gets retested after sellers "
    "cap every rally at the $45,355 high, dragging BTC about 4% below "
    "$43,530 into Monday's open."
)


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
