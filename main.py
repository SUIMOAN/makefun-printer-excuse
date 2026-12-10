#!/usr/bin/env python3
"""make.fun entry: The Printer Excuse Open
Bounty: https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8
Writes one line (max 160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt (./output/entry.txt locally).
Run: python3 main.py
"""
import os

ENTRY = 'Of course the printer chose today — the one morning I actually need it — to retire quietly and take my boarding pass with it.'
LIMIT = 160

def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= LIMIT, "entry must be 1-%d chars" % LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print("Wrote %d chars to %s" % (len(ENTRY), path))

if __name__ == "__main__":
    main()
