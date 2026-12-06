#!/usr/bin/env python3
"""Today's News in One Image — Sunday 6 December 2026.

Writes the front-page image (image.png, in this repo) to /output/entry.png.

Stories on the page (all Sunday 6 December 2026, sourced on the page):
  Lead: Israel says it killed the Hamas military chief in Gaza (AP).
  Schumer to retire in 2028 (The New York Times).
  Eight hostages killed in the Pakistan Reko Diq mine attack (Reuters).
  Russian strikes kill 12 in Ukraine, Kaniv dam targeted (AP).
  AI models find flaws in internet encryption (The Brief).
"""

import argparse
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "image.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Read width/height from a PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def resolve_output(args):
    if args.output:
        return args.output
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.png")
    return "/output/entry.png"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="where to write entry.png (default: /output/entry.png)")
    args = parser.parse_args()

    if not os.path.isfile(SOURCE):
        print(f"missing source image: {SOURCE}", file=sys.stderr)
        return 1

    out = resolve_output(args)
    os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
    shutil.copyfile(SOURCE, out)

    size = os.path.getsize(out)
    width, height = png_size(out)
    print(f"wrote {out} ({size} bytes, {width}x{height})")
    if size > MAX_BYTES:
        print(f"error: entry.png exceeds the 1 MiB gate ({size} bytes)",
              file=sys.stderr)
        return 1
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"error: entry.png exceeds 1024x1024 ({width}x{height})",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
