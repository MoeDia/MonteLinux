#!/usr/bin/env python3
"""Measure real screenshots against docs/design/README.md and print PASS/FAIL per check.

  audit-shots.py DIR    DIR holds 1920x1080 PNGs named desktop, launcher, power, level, lock
Needs Pillow. Exits non-zero on any FAIL; a missing screenshot is a FAIL.
"""
import sys
from pathlib import Path

from PIL import Image

GROUND, STRONG, INK, FAINT, ACCENT = (0, 0, 0), (74, 74, 74), (204, 204, 204), (114, 114, 114), (98, 176, 134)
results = []


def check(name, ok, got):
    results.append((ok, name, got))


def box(px, colour, x0, y0, x1, y1):
    """Bounding box of the pixels of exactly this colour inside the area."""
    pts = [(x, y) for y in range(y0, y1) for x in range(x0, x1) if px[x, y] == colour]
    if not pts:
        return None
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def ink(px, x0, y0, x1, y1, floor=60):
    """Bounding box of anything brighter than the floor (text, icons)."""
    pts = [(x, y) for y in range(y0, y1) for x in range(x0, x1) if max(px[x, y]) > floor]
    if not pts:
        return None
    return min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)


def near(c, target, tol=24):
    return all(abs(a - b) <= tol for a, b in zip(c, target))


def run(px, x, y, dx, dy, test, limit=1100):
    """Walk from (x, y) in steps of (dx, dy); return the first point whose pixel passes the test."""
    for _ in range(limit):
        x, y = x + dx, y + dy
        if not (0 <= x < 1920 and 0 <= y < 1080):
            return None
        if test(px[x, y]):
            return x, y
    return None


def span(px, x, y, test):
    """Outer edges of a frame around (x, y): first matching pixel left, right, up and down."""
    l, r = run(px, x, y, -1, 0, test), run(px, x, y, 1, 0, test)
    u, d = run(px, x, y, 0, -1, test), run(px, x, y, 0, 1, test)
    return None if None in (l, r, u, d) else (l[0], u[1], r[0], d[1])


def frame_of(px, x0, y0, x1, y1, test, run_min=30):
    """A frame's outer box: the outermost columns and rows holding an unbroken run of at
    least run_min matching pixels (text never forms such runs)."""
    def longest(cells):
        best = cur = 0
        for c in cells:
            cur = cur + 1 if test(c) else 0
            best = max(best, cur)
        return best
    cols = [x for x in range(x0, x1) if longest(px[x, y] for y in range(y0, y1)) >= run_min]
    rows = [y for y in range(y0, y1) if longest(px[x, y] for x in range(x0, x1)) >= run_min]
    return (cols[0], rows[0], cols[-1], rows[-1]) if cols and rows else None


def desktop(px):
    grey = lambda c: c == (51, 51, 51)
    green = lambda c: c[1] > 60 and c[1] > c[0] + 30
    # three chunks framed like windows: rows 8-33, the outer frames on the windows' columns x 8 and 1911
    rows = [y for y in range(0, 60) if grey(px[50, y])]
    check("bar chunks: frame rows 8 and 33", rows[:1] + rows[-1:] == [8, 33], rows[:1] + rows[-1:])
    left = min((x for x in range(0, 60) if grey(px[x, 20])), default=None)
    right = max((x for x in range(1860, 1920) if grey(px[x, 20])), default=None)
    check("bar chunks: outer frames on x 8 and 1911", (left, right) == (8, 1911), (left, right))
    clock = [x for x in range(800, 1120) if grey(px[x, 20])]
    check("clock chunk centred on 959.5", clock and (clock[0] + clock[-1]) / 2 == 959.5, clock[:1] + clock[-1:])
    # workspace 1 is current and green; the numerals 24 apart, the first slot 16 inside the frame
    here = ink(px, 9, 9, 40, 33)
    lit = [(x, y) for y in range(9, 33) for x in range(9, 40) if green(px[x, y])]
    check("current workspace green, centred on x 28.5", lit and here and abs((here[0] + here[2]) / 2 - 28.5) <= 1, here)
    slots = [ink(px, 25 + 24 * k, 9, 33 + 24 * k, 33) for k in range(1, 3)]
    check("workspace numerals 24 apart", all(s and abs((s[0] + s[2]) / 2 - (28.5 + 24 * k)) <= 1
                                             for k, s in enumerate(slots, 1)), slots)
    time = ink(px, 904, 9, 1016, 33)
    check("time centred on 959.5 (±1: the digits' shapes change every second)", time and abs((time[0] + time[2]) / 2 - 959.5) <= 1, time)
    check("workspace numerals and the time on the same rows", here and time and (here[1], here[3]) == (time[1], time[3]), (here, time))
    layout = ink(px, 1860, 9, 1910, 33)
    check("the layout's last ink 18 inside the right frame", layout and layout[2] == 1893, layout)
    check("the layout on the same rows as the time", layout and time and (layout[1], layout[3]) == (time[1], time[3]), layout)


def launcher(px, blink=None):
    """blink: the same screen half a blink later, since the caret is drawn only every other half second"""
    frame = frame_of(px, 600, 200, 1320, 900, lambda c: near(c, STRONG, 6))
    check("launcher 280 x 218, centred", frame and (frame[2] - frame[0] + 1, frame[3] - frame[1] + 1) == (280, 218)
          and (frame[0] + frame[2]) / 2 == 959.5 and (frame[1] + frame[3]) / 2 == 539.5, frame)
    if frame:
        words = ink(px, frame[0] + 20, frame[1] + 2, frame[2] - 1, frame[1] + 39, 60)
        check("field empty: no placeholder", words is None, words)
        caret = next(filter(None, (box(p, ACCENT, frame[0] + 1, frame[1] + 1, frame[0] + 40, frame[1] + 40)
                                   for p in (px, blink) if p)), None)
        check("caret at the field's left edge (x + 13)", caret and caret[0] == frame[0] + 13, caret)
        check("caret 1 px wide, like the terminal's", caret and caret[2] == caret[0], caret)
        rule = [y for y in range(frame[1] + 1, frame[1] + 60) if px[frame[0] + 5, y] == (51, 51, 51)]
        check("field 40 tall (rule on its 40th row)", rule[:1] == [frame[1] + 40], rule[:1])


def power(px):
    frame = frame_of(px, 600, 200, 1320, 900, lambda c: near(c, STRONG, 6))
    check("power menu 160 x 146, centred", frame and (frame[2] - frame[0] + 1, frame[3] - frame[1] + 1) == (160, 146)
          and (frame[0] + frame[2]) / 2 == 959.5 and (frame[1] + frame[3]) / 2 == 539.5, frame)


def level(px):
    frame = box(px, STRONG, 600, 600, 1320, 1040)
    check("level pop-up 240 x 48 at rows 786-833, centred", frame == (840, 786, 1079, 833), frame)


def lock(px):
    green = lambda c: c[1] > 80 and c[1] > c[0] + 40   # the frame's green
    rows = [y for y in range(450, 700) if any(green(px[x, y]) for x in range(940, 980))]
    mid = (rows[0] + rows[-1]) // 2 if rows else 565
    xs = [x for x in range(600, 1320) if green(px[x, mid])]
    field = (xs[0], rows[0], xs[-1], rows[-1]) if rows and xs else None
    check("lock field 200 x 40, centred on (959.5, 539.5)", field and (field[2] - field[0] + 1, field[3] - field[1] + 1) == (200, 40)
          and (field[0] + field[2]) / 2 == 959.5 and (field[1] + field[3]) / 2 == 539.5, field)
    # inside the field: the stars are green and short; a caret would be a green column 18+ tall
    inside = [(x, y) for x in range(field[0] + 2, field[2] - 1) for y in range(field[1] + 2, field[3] - 1)
              if green(px[x, y])] if field else []
    check("the stars are green", len(inside) > 20, len(inside))
    tall = [x for x in {p[0] for p in inside} if sum(1 for p in inside if p[0] == x) >= 18]
    check("no caret in the lock field", field and tall == [], tall)


SCREENS = {"desktop": desktop, "launcher": launcher, "power": power, "level": level, "lock": lock}


def main() -> int:
    folder = Path(sys.argv[1])
    for name, fn in SCREENS.items():
        path = folder / f"{name}.png"
        if not path.exists():
            check(f"{name}: screenshot present", False, "missing")
            continue
        im = Image.open(path).convert("RGB")
        if im.size != (1920, 1080):
            check(f"{name}: 1920 x 1080", False, im.size)
            continue
        blink = folder / f"{name}-blink.png"
        fn(im.load(), *([Image.open(blink).convert("RGB").load()] if blink.exists() else []))
    for ok, name, got in results:
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"   (got {got})"))
    fails = sum(not ok for ok, _, _ in results)
    print(f"{len(results) - fails} passed, {fails} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
