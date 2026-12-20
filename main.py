"""Santa's Reindeer Caught Napping on the Job - make.fun entry.

Copies the shipped wordless picture (asset.png, 1024x1024) to
/output/entry.png, checking the gate limits on the way: a whole PNG,
at most 1 MiB, exactly 1024 by 1024 pixels.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "asset.png")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576


def png_size(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("asset is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"asset too large: {size} bytes")
    if png_size(SOURCE) != (1024, 1024):
        raise ValueError("asset is not 1024x1024")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Read the copy back so a truncated write fails here, not at the gate.
    if png_size(DEST) != (1024, 1024) or os.path.getsize(DEST) != size:
        raise ValueError("copied entry failed read-back check")
    print(f"wrote {DEST} ({size} bytes)")


if __name__ == "__main__":
    main()
