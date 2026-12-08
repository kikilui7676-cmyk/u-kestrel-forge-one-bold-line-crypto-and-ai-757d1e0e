#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, checkable prediction about crypto and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line commits to a concrete outcome:
a named payment protocol (x402) overtaking a named incumbent (Visa's
cross-border flow) by a dated deadline, with no human in the loop.
"""

import os

LINE = (
    "By June 2027, AI agents paying each other over x402 move more "
    "dollars than Visa moves cross-border, and no human signs a "
    "single payment."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
