#!/usr/bin/env python3
"""Stdlib-only plot: data.dat (x y per line) -> a real PNG scatter.
Lecture used matplotlib; not installed here, so encode PNG by hand
(zlib + struct) instead of pretending."""
import argparse, struct, zlib

p = argparse.ArgumentParser()
p.add_argument("-i", required=True)
p.add_argument("-o", required=True)
a = p.parse_args()
pts = [tuple(map(float, l.split())) for l in open(a.i) if l.strip()]
W = H = 200
img = bytearray(b"\xff\xff\xff" * W * H)
mx = max(x for x, _ in pts) or 1
my = max(y for _, y in pts) or 1
for x, y in pts:
    px, py = int(x / mx * (W - 20)) + 10, H - 10 - int(y / my * (H - 20))
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            i = ((py + dy) * W + px + dx) * 3
            img[i:i+3] = b"\x00\x00\x00"
raw = b"".join(b"\x00" + bytes(img[r*W*3:(r+1)*W*3]) for r in range(H))
def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
open(a.o, "wb").write(png)
print(f"plot.py: {len(pts)} points -> {a.o}")
