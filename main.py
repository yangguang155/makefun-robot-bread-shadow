#!/usr/bin/env python3
"""Entry: One Image: A Friendly Robot Trying to Bake Bread.
Copies entry.png byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.png."""
import os, shutil, sys
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        print(f"entry.png {size} over 1MiB", file=sys.stderr); return 1
    print(f"wrote {dst} ({size} bytes)"); return 0
if __name__ == "__main__":
    sys.exit(main())
