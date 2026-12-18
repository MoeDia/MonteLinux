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
    frame = [y for y in range(1000, 1080) if near(px[400, y], STRONG)]
    check("bar frame rows 1043-1075", frame[:1] + frame[-1:] == [1043, 1075], frame[:1] + frame[-1:])
    left = run(px, -1, 1059, 1, 0, lambda c: near(c, STRONG))
    check("bar left edge at x 8", left and left[0] == 8, left)
    lit = [(x, y) for y in range(1044, 1075) for x in range(900, 1020) if px[x, y][1] > 60 and px[x, y][1] > px[x, y][0] + 30]
    here = (min(p[0] for p in lit), min(p[1] for p in lit), max(p[0] for p in lit), max(p[1] for p in lit)) if lit else None
    check("current workspace brackets 16 x 13", here and (here[2] - here[0] + 1, here[3] - here[1] + 1) == (16, 13), here)
    check("brackets centred on row 1059", here and (here[1] + here[3]) / 2 == 1059, here)
    # every workspace has a 16 px slot, 18 apart; a slot is used when a numeral sits inside it
    used = [x for x in (here[0] + 18 * k for k in range(-9, 10))
            if any(px[c, y][0] > 60 for c in range(x + 3, x + 13) for y in range(1054, 1065))] if here else []
    check("workspaces centred on 959.5", used and abs((used[0] + used[-1] + 15) / 2 - 959.5) <= 0.5, used)
    en, ain = ink(px, 1840, 1048, 1873, 1072), ink(px, 1874, 1048, 1905, 1072)
    check("EN on rows 1055-1063", en and (en[1], en[3]) == (1055, 1063), en)
    check("ain on the same rows as EN", en and ain and (ain[1], ain[3]) == (en[1], en[3]), ain)


def launcher(px, blink=None):
    """blink: the same screen half a blink later, since the caret is drawn only every other half second"""
    frame = frame_of(px, 600, 200, 1320, 900, lambda c: near(c, STRONG, 6))
    check("launcher 280 x 218, centred", frame and (frame[2] - frame[0] + 1, frame[3] - frame[1] + 1) == (280, 218)
          and (frame[0] + frame[2]) / 2 == 959.5 and (frame[1] + frame[3]) / 2 == 539.5, frame)
    if frame:
        holder = ink(px, frame[0] + 20, frame[1] + 2, frame[2] - 1, frame[1] + 39, 60)
        check("placeholder centred on 959.5", holder and abs((holder[0] + holder[2]) / 2 - 959.5) <= 0.5, holder)
        caret = next(filter(None, (box(p, ACCENT, frame[0] + 1, frame[1] + 1, frame[0] + 40, frame[1] + 40)
                                   for p in (px, blink) if p)), None)
        check("caret at the field's left edge (x + 13)", caret and caret[0] == frame[0] + 13, caret)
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
