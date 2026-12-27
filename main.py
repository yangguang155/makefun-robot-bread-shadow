#!/usr/bin/env python3
"""Deliver the robot-bread picture for the make.fun image bounty.

The artwork ships beside this script as entry.png. Running the
program places an exact copy at $MAKEFUN_OUTPUT_DIR/entry.png,
falling back to /output when that variable is not set.
"""

import os
import shutil
import sys

MAX_IMAGE_BYTES = 1048576
IMAGE_NAME = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def looks_like_png(path):
    """True when the file opens with the eight-byte PNG signature."""
    with open(path, "rb") as handle:
        return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE


def destination_directory():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return configured if configured else "/output"


def deliver(source_path, target_path):
    if os.path.abspath(source_path) == os.path.abspath(target_path):
        return
    shutil.copyfile(source_path, target_path)


def main():
    script_folder = os.path.dirname(os.path.abspath(__file__))
    artwork = os.path.join(script_folder, IMAGE_NAME)
    output_folder = destination_directory()
    os.makedirs(output_folder, exist_ok=True)
    delivered = os.path.join(output_folder, IMAGE_NAME)
    deliver(artwork, delivered)
    delivered_size = os.path.getsize(delivered)
    if not looks_like_png(delivered):
        print("delivered file is not a PNG image", file=sys.stderr)
        return 1
    if delivered_size > MAX_IMAGE_BYTES:
        print("entry.png exceeds the one-mebibyte limit", file=sys.stderr)
        return 1
    print("entry.png delivered, %d bytes" % delivered_size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
