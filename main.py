#!/usr/bin/env python3
"""make.fun entry: One Word Monday.

Writes a single word capturing Monday to $MAKEFUN_OUTPUT_DIR/entry.txt,
then reads it back and verifies it against the competition gate:
UTF-8, 1-16 characters, not only whitespace, a single word.

Standard library only.
"""

import os
import sys

ENTRY = "Reentry"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        back = f.read()

    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= 16:
        print("entry length %d outside 1-16" % len(back), file=sys.stderr)
        return 1
    if not back.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if " " in back:
        print("entry must be a single word", file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(back), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
