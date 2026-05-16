"""
Generate a simple app logo (assets/logo.png) without external image dependencies.
Uses only the struct module to write a valid minimal PNG.
"""

import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGO_PATH = ROOT / "assets" / "logo.png"


def _chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type + data) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def create_logo(width: int = 128, height: int = 128) -> None:
    """Write a gradient-style purple PNG logo."""
    LOGO_PATH.parent.mkdir(parents=True, exist_ok=True)

    raw_rows = []
    for y in range(height):
        row = bytearray([0])  # filter byte
        for x in range(width):
            # Gradient purple / blue tones
            r = int(102 + (x / width) * 80)
            g = int(126 + (y / height) * 40)
            b = int(234 - (x / width) * 60)
            row.extend([r, g, b, 255])
        raw_rows.append(bytes(row))

    compressed = zlib.compress(b"".join(raw_rows), 9)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", compressed)
    png += _chunk(b"IEND", b"")

    LOGO_PATH.write_bytes(png)
    print(f"Logo created: {LOGO_PATH}")


if __name__ == "__main__":
    create_logo()
