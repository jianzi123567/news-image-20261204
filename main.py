#!/usr/bin/env python3
"""Publish the bundled front page for Friday 4 December 2026.

The repository ships entry.png, a 1024-by-1024 newspaper front page
summing up the day's world news in four panels: the Senate hearing of
Nvidia chief Jensen Huang, the UAE leaving the Sudan peace group, the
strongest El Nino on record, and the quake in Turkey's Corum province.

Running this script copies those exact bytes to /output/entry.png.
It first proves the bundled file is really a PNG of the size the
bounty allows, then proves the copy matches byte for byte. The script
touches no network, reads no clock and rolls no dice, so every run
produces the same output file. It exits 0 on success and 1 when the
bundled image is missing or fails inspection.
"""

import hashlib
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")

MAX_BYTES = 1_048_576
EDGE = 1024
PNG_MAGIC = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))


def fingerprint(data):
    """SHA-256 of data, as lowercase hex."""
    return hashlib.sha256(data).hexdigest()


def inspect_image(data):
    """Refuse data that is not a small square PNG.

    A PNG always opens with its eight-byte magic, and its first chunk
    is always IHDR, whose payload starts with width and height as two
    big-endian unsigned 32-bit numbers.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(
            "bundled image is %d bytes, above the %d-byte limit"
            % (len(data), MAX_BYTES)
        )
    if data[:8] != PNG_MAGIC:
        raise ValueError("bundled image lacks the PNG magic bytes")
    if data[12:16] != b"IHDR":
        raise ValueError("bundled image has no IHDR chunk up front")
    width, height = struct.unpack_from(">II", data, 16)
    if width != EDGE or height != EDGE:
        raise ValueError(
            "bundled image is %dx%d, the bounty wants %dx%d"
            % (width, height, EDGE, EDGE)
        )


def emit(data):
    """Place data at /output/entry.png and confirm the copy."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(data)
    if fingerprint(DESTINATION.read_bytes()) != fingerprint(data):
        raise ValueError("the copy at %s differs from the bundled image"
                         % DESTINATION)


def run():
    """Read, inspect, publish, report. Returns a process exit code."""
    if not BUNDLED.is_file():
        print("missing bundled image: %s" % BUNDLED, file=sys.stderr)
        return 1
    try:
        data = BUNDLED.read_bytes()
        inspect_image(data)
        emit(data)
    except (OSError, ValueError) as trouble:
        print("cannot publish: %s" % trouble, file=sys.stderr)
        return 1
    print("published %s (%d bytes)" % (DESTINATION, len(data)))
    print("sha256 %s" % fingerprint(data))
    return 0


if __name__ == "__main__":
    sys.exit(run())
