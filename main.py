#!/usr/bin/env python3
"""One Image: a flour-dusted kitchen robot proudly holding a lopsided sourdough loaf.
entry.jpg generated whole with Nano Banana 3 on 2026-12-17 and
viewed before entry. Hand-written wrapper 2026-12-17."""
import os
import shutil
from pathlib import Path


def main():
    picture = Path(__file__).resolve().parent / "entry.jpg"
    data = picture.read_bytes()
    assert data[:2] == b"\xff\xd8", "real JPEG"
    assert len(data) > 100000, "full picture, no thumbnail"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(picture, out / "entry.jpg")
    print("he baked it himself; %d bytes" % len(data))


if __name__ == "__main__":
    main()
