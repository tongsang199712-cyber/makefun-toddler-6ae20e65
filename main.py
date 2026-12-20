"""Toddler's One-Line Negotiation.

Writes one funny line (at most 120 characters) that a toddler says
while negotiating bedtime with a parent, to /output/entry.txt.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "I not sleepy, my bed is awake. It needs one more story so it can "
    "close its eyes — I'm just helping it listen."
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print("wrote", path, len(LINE), "chars")


if __name__ == "__main__":
    main()
