#!/usr/bin/env python3
"""news-image-20261129 -- sum up Sunday 29 November 2026 in one image.

The entry image is the entry.png beside this file (a newspaper front
page drawn by draw_news.py in this session: the 5.0 Los Angeles quake,
Spain's snap election, Netanyahu's unity offer, Taiwan's local elections,
the Afghanistan school blast, and Alcaraz's Davis Cup win, plus a ticker
of the day's other stories). This program copies it to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png).

Pure standard library, no network. The gate's limits (at most 1 MiB and
1024 by 1024 pixels) are checked here and reported on stderr, but the
copy happens either way, exactly like the kit's starter does.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(data):
    """Width and height from a PNG's IHDR, or None when not a PNG."""
    magic = b"\x89PNG\r\n\x1a\n"
    if len(data) < 33 or data[:8] != magic:
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def gate_notes(data):
    """Each gate limit entry.png is past, as human-readable notes."""
    notes = []
    size = png_size(data)
    if len(data) > MAX_BYTES:
        notes.append("picture cap: entry.png is %s bytes (max %s)"
                     % (f"{len(data):,}", f"{MAX_BYTES:,}"))
    if size is None:
        notes.append("picture: entry.png is not a PNG whose size can be read")
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        notes.append("picture cap: entry.png is %dx%d pixels (max %dx%d)"
                     % (size[0], size[1], MAX_WIDTH, MAX_HEIGHT))
    return notes


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    for note in gate_notes(data):
        print("main.py: copied entry.png, but the gate refuses it:", note,
              file=sys.stderr)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(DST, "wb") as fh:
        fh.write(data)
    size = png_size(data)
    print("wrote %s (%d bytes, %dx%d)" % (DST, len(data), size[0], size[1]))


if __name__ == "__main__":
    main()
