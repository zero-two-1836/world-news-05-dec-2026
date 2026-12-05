#!/usr/bin/env python3
"""Write the 5 December 2026 world-news image to the output directory.

Standard library only. Copies the shipped entry.png next to this file
into MAKEFUN_OUTPUT_DIR (or /output) as entry.png, byte for byte.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    # entry.png ships beside this file in the repository; copy it verbatim.
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
