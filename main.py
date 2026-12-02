#!/usr/bin/env python3
"""The Dinner Table Argument Line — writes one unpopular food opinion.

Entry for the make.fun bounty "The Dinner Table Argument Line":
one plain-text sentence, a single line, giving an unpopular food opinion
that could spark an argument at a dinner table.
"""

import os

LINE = "I take the last slice without asking \u2014 the person who paid already ate three, and the box is on my side of the table."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
