#!/usr/bin/env python3
"""news-image-20261129 V2 — "The Sunday World, Evening Edition".

Submitted entrypoint (Python 3.13, standard library only). The image is
shipped beside this file as entry.png; the program copies it to the
output directory the grader provides and verifies it against the gate:
a whole PNG, at most 1024x1024 pixels and at most 1 MiB.

Run by the grader as: python3 -P -s main.py (from any directory).
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    data = open(dst, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert data[12:16] == b"IHDR", "PNG has no IHDR chunk"
    assert len(data) <= MAX_BYTES, "entry.png over 1 MiB: %d bytes" % len(data)
    width, height = struct.unpack(">II", data[16:24])
    assert width <= MAX_SIDE and height <= MAX_SIDE, (
        "entry.png over 1024x1024: %dx%d" % (width, height))
    print("entry.png %d bytes %dx%d sha256=%s" % (
        len(data), width, height, hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
