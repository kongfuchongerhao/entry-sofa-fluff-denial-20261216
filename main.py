#!/usr/bin/env python3
"""Emit the sofa-fluff denial picture as entry.png.

The bounty asks for one original 1024x1024 picture: a golden
retriever sitting proudly amid exploded sofa cushion fluff,
pretending it never touched the cushion. The artwork ships in this
repository as entry.png; this program checks it against the gate
(whole PNG, 1024x1024, at most 1 MiB) and copies it into
$MAKEFUN_OUTPUT_DIR (default /output).
"""

from __future__ import annotations

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def source_path() -> Path:
    """The artwork beside this script, wherever the repo is mounted."""
    return Path(__file__).resolve().parent / "entry.png"


def validate(data: bytes) -> tuple[int, int]:
    """Return (width, height), raising if the gate would refuse it."""
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # The IHDR chunk follows the signature: length (4), type (4),
    # then width and height as big-endian uint32.
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if b"IEND" not in data[-32:]:
        raise ValueError("entry.png looks truncated: no IEND near the end")
    return width, height


def run() -> int:
    source = source_path()
    data = source.read_bytes()
    width, height = validate(data)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.png"
    shutil.copyfile(source, destination)
    # The grader reads /output as a different user than the program,
    # so the picture must stay world-readable whatever mode the
    # repository copy arrived with.
    destination.chmod(0o644)
    if destination.read_bytes() != data:
        raise ValueError("copied entry.png differs from the repository artwork")
    sys.stdout.write(
        "entry.png: %dx%d, %d bytes -> %s\n"
        % (width, height, len(data), destination)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
