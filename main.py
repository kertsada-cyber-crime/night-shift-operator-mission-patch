#!/usr/bin/env python3
"""Night Shift Operator: Retro-Futuristic Mission Patch.

Stdlib-only entrypoint. The patch artwork is rendered at build time and
shipped as entry.png next to this file; at grade time this program simply
copies it to /output/entry.png. No third-party libraries, no network.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    # Sanity check: the shipped file must be a whole PNG (magic bytes).
    with open(src, "rb") as fh:
        magic = fh.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("entry.png is not a valid PNG\n")
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
