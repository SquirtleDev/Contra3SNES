#!/usr/bin/env python3
"""Write the Contra III placeholder app icon PNG at any square size.

Original generated placeholder (dark jungle gradient, red title text,
SNES-style buttons) until the user supplies cover art. Pure stdlib PNG
writer so CI needs neither Pillow nor sips. No game art is embedded.

Usage: make_icon.py <output.png> [size]
"""
import struct
import sys
import zlib

# 5x7 bitmap font for the letters we need.
FONT = {
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    " ": ["00000"] * 7,
}


def pixel(x, y, s):
    # vertical jungle gradient
    t = y / max(1, s - 1)
    r = int(10 + 18 * t)
    g = int(42 - 22 * t)
    b = int(24 - 10 * t)
    # diagonal light streaks
    if ((x + y) % max(8, s // 9)) < max(2, s // 64):
        r += 10; g += 16; b += 8
    # SNES button circles along the bottom (purple/lavender)
    for i, (cx, cy, col) in enumerate([
        (0.30, 0.80, (165, 143, 208)), (0.50, 0.86, (134, 87, 194)),
        (0.70, 0.80, (165, 143, 208)),
    ]):
        dx, dy = x / s - cx, y / s - cy
        if dx * dx + dy * dy < 0.075 ** 2:
            return col
    return (r, g, b)


def draw_text(px, s, text, cy_frac, scale_frac, color, shadow=(0, 0, 0)):
    cell = max(1, int(s * scale_frac))
    width = len(text) * 6 * cell - cell
    x0 = (s - width) // 2
    y0 = int(s * cy_frac) - 7 * cell // 2
    for pass_i, (ox, oy, col) in enumerate([(cell // 3, cell // 3, shadow), (0, 0, color)]):
        for ci, ch in enumerate(text):
            glyph = FONT[ch]
            for gy, row in enumerate(glyph):
                for gx, bit in enumerate(row):
                    if bit != "1":
                        continue
                    for yy in range(cell):
                        for xx in range(cell):
                            x = x0 + ci * 6 * cell + gx * cell + xx + ox
                            y = y0 + gy * cell + yy + oy
                            if 0 <= x < s and 0 <= y < s:
                                px[y][x] = col


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "AppIcon1024.png"
    size = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
    px = [[pixel(x, y, size) for x in range(size)] for y in range(size)]
    draw_text(px, size, "CONTRA", 0.34, 0.020, (232, 48, 40))
    draw_text(px, size, "III", 0.56, 0.026, (245, 220, 120))
    raw = b"".join(
        b"\x00" + b"".join(struct.pack("BBB", *px[y][x]) for x in range(size))
        for y in range(size)
    )
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 6))
           + chunk(b"IEND", b""))
    with open(out, "wb") as f:
        f.write(png)
    print(f"{out}: {size}x{size} placeholder icon")


if __name__ == "__main__":
    main()
