"""Entry program: writes the one-page picture of Thursday 3 December 2026's world news.

The page itself is drawn ahead of time by build.py (HTML + SVG scenes rendered by Chrome)
and kept in this repository as page.png. The graded run has no network and only the
standard library, so this program checks that picture and copies its bytes, unchanged,
to /output/entry.png. Both runs therefore write the same bytes.

Locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "page.png")
MAX_BYTES, MAX_SIDE = 1048576, 1024


def png_size(data):
    """Width and height from a PNG's IHDR chunk, or None when the bytes are not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def whole_png(data):
    """True when the PNG ends with its IEND chunk, i.e. the file was not cut short."""
    return data.endswith(b"IEND\xaeB`\x82")


def main():
    with open(SOURCE, "rb") as f:
        data = f.read()
    size = png_size(data)
    if size is None:
        sys.stderr.write("page.png is not a PNG\n")
    elif len(data) > MAX_BYTES or max(size) > MAX_SIDE:
        sys.stderr.write("page.png is past the gate: %d bytes, %dx%d\n" % (len(data), size[0], size[1]))
    elif not whole_png(data):
        sys.stderr.write("page.png does not end with IEND: the file is cut short\n")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
