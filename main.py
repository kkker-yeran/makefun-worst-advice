#!/usr/bin/env python3
"""Worst advice ever followed, in one line (max 160 chars)."""
import argparse, os
from pathlib import Path
LINE = ("'Work smarter, not harder,' they said, so I automated my whole job; "
        "HR noticed, automated me, and now my script has dental and I don't.")
def main():
    p = argparse.ArgumentParser(description="Write the entry line.")
    p.add_argument("--output", default="/output/entry.txt")
    args = p.parse_args()
    assert LINE and "\n" not in LINE and "  " not in LINE and LINE == LINE.strip()
    assert LINE.isascii() and len(LINE) <= 160, len(LINE)
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
