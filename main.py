#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest One-Line Excuse for Being Late.

Writes a single line -- the funniest excuse for being late -- to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "A mime built an invisible wall across my driveway and charged me "
    "rent for the view, so I was late haggling my way out."
)


def main() -> None:
    # Guard the gate: one line, 1-200 UTF-8 chars, not only whitespace.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
