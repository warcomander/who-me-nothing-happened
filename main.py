#!/usr/bin/env python3
"""Who, Me? Nothing Happened Here.

A pristine golden retriever sits bolt upright on the only intact strip
of an exploded teal sofa, smug side-glance, spring halo, fluff crater,
tassel hooked on its hind paw. It touched nothing.

Stdlib-only: decodes the embedded picture and writes one 1024x1024 PNG
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png),
byte-identical on every run.
"""
import base64
import os
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from picture import PICTURE_PNG_BASE64


def check_picture(png: bytes) -> None:
    assert png[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", png[16:24])
    assert (width, height) == (1024, 1024), (width, height)
    assert len(png) <= 1_048_576, len(png)


def main() -> None:
    png = base64.b64decode(PICTURE_PNG_BASE64)
    check_picture(png)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(png)


if __name__ == "__main__":
    main()
