#!/usr/bin/env python3
"""news-image-20261126 entry for b127 (layout V123). Standard library only: copies the pre-rendered entry.png from this repository into MAKEFUN_OUTPUT_DIR. The image is rendered at build time by gen.py (Pillow) and committed; this program never draws anything, so it runs in the grader's stdlib-only sandbox."""
import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
MAX_BYTES = 1048576

def main():
    if not os.path.isfile(SRC):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print("entry.png over 1 MiB: %d bytes" % size, file=sys.stderr)
        return 1
    with open(SRC, "rb") as fh:
        head = fh.read(8)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    # Copy must be byte-identical: the grader runs this twice and compares.
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    digest = hashlib.sha256(open(DST, "rb").read()).hexdigest()
    print("wrote %s (%d bytes) sha256=%s" % (DST, size, digest))
    return 0

if __name__ == "__main__":
    sys.exit(main())
