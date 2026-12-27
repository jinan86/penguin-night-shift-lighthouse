#!/usr/bin/env python3
"""The Penguin on the Night Shift at the Tiny Lighthouse.

Writes the entry picture to /output/entry.png. The picture is a JPEG
(1024x1024, well under 1 MiB), which the gate accepts at that path:
a lone sleepy penguin in a yellow rain hat and red scarf stands on a
stack of books so it can reach the lamp of a lighthouse barely taller
than itself, coffee mug in one flipper, turning the lamp crank with
the other, while its warm beam guides three yawning little boats home.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.jpg")
TARGET = "/output/entry.png"


def validate(path):
    """Refuse to ship anything the gate would reject."""
    size = os.path.getsize(path)
    if not 0 < size <= 1_048_576:  # 1 MiB gate
        raise SystemExit(f"picture is {size} bytes, outside the 1 MiB gate")
    with open(path, "rb") as fh:
        head = fh.read(3)
    if head[:3] != b"\xff\xd8\xff":  # JPEG start-of-image marker
        raise SystemExit("picture.jpg is not a whole JPEG")


def main():
    validate(SOURCE)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    validate(TARGET)


if __name__ == "__main__":
    main()
