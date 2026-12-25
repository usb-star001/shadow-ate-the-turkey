"""Paws Up - My Shadow Ate the Turkey.

Writes the entry picture (entry.png beside this file) to the output
directory: $MAKEFUN_OUTPUT_DIR, default /output.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as fh:
        head = fh.read(8)
    if not (head.startswith(b"\xff\xd8") or head.startswith(b"\x89PNG")):
        print("entry.png is not a JPEG or PNG", file=sys.stderr)
        return 1
    if os.path.getsize(src) > 1_048_576:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
