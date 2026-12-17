"""Recolour Void Linux's official logo (void-linux/void-linux.github.io, assets/img/voidlogo.png) to the Ensō palette:
the two green arcs -> muted / faint, the black VOID wordmark -> ink. Alpha (anti-aliasing) is kept as drawn."""
import struct, zlib, sys
sys.path.insert(0, "chk")
from measure import load
W, H, bpp, R = load("logo/voidlogo-official.png")
INK, MUTED, FAINT = (0xeb, 0xd3, 0xa2), (0xaa, 0x99, 0x77), (0x6d, 0x64, 0x50)
out = bytearray()
for y in range(H):
    out.append(0); row = R[y]
    for x in range(W):
        r, g, b, a = row[x * 4:x * 4 + 4]
        if a == 0: out += bytes((0, 0, 0, 0)); continue
        if g - max(r, b) > 12:                        # green arcs: lighter tone -> faint, darker -> muted
            c = FAINT if g > 150 else MUTED
        else:                                          # the black wordmark (and its grey edge pixels)
            c = INK
        out += bytes((*c, a))
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(bytes(out), 9)) + chunk(b"IEND", b"")
open("logo/voidlogo-enso.png", "wb").write(png)
