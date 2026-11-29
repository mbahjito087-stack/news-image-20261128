#!/usr/bin/env python3
"""Render the 28 November 2026 world-news front page to /output/entry.png.

The front page itself ships in this repository as ``asset.jpg`` (a
1024x1024 JPEG). This program does not draw anything: it inspects the
shipped file, confirms it is one whole JPEG inside the bounty's limits,
and then copies it unchanged to the path the bounty reads. Because the
copy is byte-for-byte and the program touches no network, no clock and
no randomness, every run writes exactly the same bytes.

Only the Python standard library is used.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "asset.jpg")
TARGET = "/output/entry.png"
BYTE_LIMIT = 1024 * 1024
SIDE_LIMIT = 1024


def abort(reason):
    """Print a failure and stop with a non-zero exit code."""
    print("error: %s" % reason, file=sys.stderr)
    sys.exit(1)


def read_jpeg_size(data):
    """Walk a JPEG's segments and return (width, height) of its frame.

    A JPEG starts with SOI (FF D8) and stores its dimensions in the
    first SOF marker (C0, C1 or C2). Every segment except the standalone
    ones carries a two-byte big-endian length that includes the length
    field itself, so the walk steps 2 + length bytes per segment.
    """
    if data[:2] != b"\xff\xd8":
        abort("asset.jpg does not start with a JPEG SOI marker")
    offset = 2
    while offset + 1 < len(data):
        if data[offset] != 0xFF:
            abort("asset.jpg has a bad marker at offset %d" % offset)
        marker = data[offset + 1]
        if marker == 0xD9:  # EOI reached without seeing a frame header
            break
        if marker == 0xDA:  # SOS: compressed data follows, no frame yet
            break
        if marker in (0x01,) or 0xD0 <= marker <= 0xD7:
            offset += 2  # standalone marker, no length field
            continue
        if offset + 4 > len(data):
            abort("asset.jpg ends inside a segment header")
        seg_len = (data[offset + 2] << 8) | data[offset + 3]
        if seg_len < 2 or offset + 2 + seg_len > len(data):
            abort("asset.jpg has a bad segment length at offset %d" % offset)
        if marker in (0xC0, 0xC1, 0xC2):
            if seg_len < 7:
                abort("asset.jpg has a truncated frame header")
            height = (data[offset + 5] << 8) | data[offset + 6]
            width = (data[offset + 7] << 8) | data[offset + 8]
            if data[offset + 9] not in (1, 3):
                abort("asset.jpg has %d colour components, expected 1 or 3"
                      % data[offset + 9])
            return width, height
        offset += 2 + seg_len
    abort("asset.jpg has no JPEG frame header")


def main():
    try:
        with open(ASSET, "rb") as handle:
            image = handle.read()
    except OSError as exc:
        abort("cannot read asset.jpg: %s" % exc)
    if len(image) > BYTE_LIMIT:
        abort("asset.jpg is %d bytes, over the 1 MiB limit" % len(image))
    if image[-2:] != b"\xff\xd9":
        abort("asset.jpg is not a whole JPEG (missing EOI marker)")
    width, height = read_jpeg_size(image)
    if width < 1 or height < 1:
        abort("asset.jpg has an empty frame (%dx%d)" % (width, height))
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        abort("asset.jpg is %dx%d, over the 1024x1024 limit"
              % (width, height))
    digest = hashlib.sha256(image).hexdigest()
    try:
        os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    except OSError as exc:
        abort("cannot create %s: %s" % (os.path.dirname(TARGET), exc))
    try:
        with open(TARGET, "wb") as handle:
            handle.write(image)
    except OSError as exc:
        abort("cannot write %s: %s" % (TARGET, exc))
    with open(TARGET, "rb") as handle:
        written = handle.read()
    if written != image:
        abort("the copy at %s does not match asset.jpg" % TARGET)
    if hashlib.sha256(written).hexdigest() != digest:
        abort("the copy at %s failed its SHA-256 check" % TARGET)
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (TARGET, width, height, len(image), digest))


if __name__ == "__main__":
    main()
