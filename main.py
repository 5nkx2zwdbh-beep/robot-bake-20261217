#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Brief: a square 1024x1024 picture of a tiny, earnest kitchen
robot dusted in flour, proudly holding a hilariously lopsided
loaf of sourdough bread. Family-friendly, one clear comic idea.
entry.jpg was generated whole with Nano Banana 3 on 2026-12-17
and viewed before entry: flour-dusted robot, giant leaning loaf
held overhead, warm bakery, no text in frame.
Hand-written wrapper 2026-12-17.
"""
import os
import shutil
from pathlib import Path


def load_picture():
    # The picture ships beside this file in the repository.
    picture = Path(__file__).resolve().parent / "entry.jpg"
    data = picture.read_bytes()
    # A real JPEG starts with the FF D8 marker.
    assert data[:2] == b"\xff\xd8", "real JPEG"
    # Full 1024x1024 picture, never a thumbnail.
    assert len(data) > 100000, "full picture, no thumbnail"
    return picture, data


def main():
    picture, data = load_picture()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(picture, out / "entry.jpg")
    print("he baked it himself, flour and all; %d bytes" % len(data))


if __name__ == "__main__":
    main()
