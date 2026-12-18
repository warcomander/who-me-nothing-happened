#!/usr/bin/env python3
"""Who, Me? Nothing Happened Here.

A pristine golden retriever sits bolt upright on the only intact strip
of an exploded teal sofa, smug side-glance, spring halo, dog-shaped
fluff crater, tassel hooked on its hind paw, feather on its tail.
It touched nothing.

Stdlib-only: reads the bundled picture.png beside this file, validates
it, and writes it as one 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png), byte-identical on every run.
"""
import os
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_picture(png: bytes) -> None:
    """Fail loudly unless png is a whole 1024x1024 PNG within the cap."""
    assert png[:8] == PNG_SIGNATURE, "not a PNG"
    width, height = struct.unpack(">II", png[16:24])
    assert (width, height) == (1024, 1024), (width, height)
    assert len(png) <= MAX_BYTES, len(png)


def load_picture() -> bytes:
    png = PICTURE.read_bytes()
    check_picture(png)
    return png


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main() -> None:
    # Deterministic by construction: the same validated bytes every run,
    # no clock, no randomness, no network, no third-party imports.
    png = load_picture()
    target = output_path()
    target.write_bytes(png)
    assert target.read_bytes() == png, "write did not round-trip"


if __name__ == "__main__":
    main()
