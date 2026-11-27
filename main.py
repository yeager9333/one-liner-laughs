#!/usr/bin/env python3
"""Copy entry.txt to $MAKEFUN_OUTPUT_DIR/entry.txt (program/v1 harness).

Stdlib only, no network. Refuses when entry.txt is missing and verifies
the copy is byte-identical, failing loudly otherwise.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    if not src.is_file():
        print("error: entry.txt is missing", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.txt"
    shutil.copyfile(src, dst)
    if src.read_bytes() != dst.read_bytes():
        print("error: copied entry.txt differs from source", file=sys.stderr)
        return 1
    print(f"copied {src} -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
