#!/usr/bin/env python3
"""Honest Review From The Top Of Your Keyboard — the cat's one-line review."""

import os

LINE = "Ten out of ten as a food source, four out of ten as a doorman, and I've been drafting your performance review since the day you moved into my apartment."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
print(LINE)
