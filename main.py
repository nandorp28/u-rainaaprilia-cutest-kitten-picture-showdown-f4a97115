"""Cutest Kitten Picture Showdown — entry program.

Reads the AI-generated kitten picture shipped beside this file
(`kitten.png`), validates it against the competition gate (whole PNG,
at most 1 MiB, at most 1024x1024 px), and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output).

Stdlib only: hashlib, os, struct, sys. No network, no third-party packages.
Deterministic: repeated runs produce byte-identical output.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SOURCE_NAME = "kitten.png"
OUTPUT_NAME = "entry.png"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def read_png_dimensions(data):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    if len(data) < 33:
        return None
    if data[:8] != PNG_MAGIC:
        return None
    # IHDR is the first chunk: length (4) + type "IHDR" (4) + data (13).
    length = struct.unpack(">I", data[8:12])[0]
    chunk_type = data[12:16]
    if chunk_type != b"IHDR" or length != 13:
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, OUTPUT_NAME)

    try:
        with open(source_path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        return fail("cannot read %s: %s" % (source_path, exc))

    if data[:8] != PNG_MAGIC:
        return fail("kitten.png is not a PNG file")

    if len(data) > MAX_BYTES:
        return fail(
            "kitten.png is %d bytes, over the 1 MiB gate" % len(data)
        )

    dimensions = read_png_dimensions(data)
    if dimensions is None:
        return fail("kitten.png has no readable IHDR chunk")
    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        return fail(
            "kitten.png is %dx%d, over the 1024x1024 gate"
            % (width, height)
        )

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        return fail("cannot write %s: %s" % (output_path, exc))

    try:
        written = os.path.getsize(output_path)
    except OSError as exc:
        return fail("cannot verify %s: %s" % (output_path, exc))
    if written != len(data):
        return fail(
            "wrote %d bytes but expected %d" % (written, len(data))
        )

    print(
        "wrote %s (%d bytes, %dx%d, sha256 %s)"
        % (
            output_path,
            written,
            width,
            height,
            hashlib.sha256(data).hexdigest(),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
