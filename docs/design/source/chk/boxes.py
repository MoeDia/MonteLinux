"""Box symmetry: find every square-cornered 1px frame on a screen, then measure the inner padding from the
content's ink to the frame. Text is measured optically: top = the first row carrying >=15% of that line's
densest row (cap tops/ascenders, not stray dots); bottom = the baseline, the last row carrying >=35% of the
densest row (descenders ignored)."""
import sys
sys.path.insert(0, "chk")
from audit import TOK, near, on_palette

FRAMES = [TOK[k] for k in ("line", "line_strong", "ink", "muted", "accent", "faint")]


def fidx(p):
    for i, c in enumerate(FRAMES):
        if near(p, c, 6): return i
    return -1


def detect(im, minw=24, minh=16, region=None):
    x0r, y0r, x1r, y1r = region or (0, 0, im.w, im.h)
    runs = {}
    for y in range(y0r, y1r):
        x = x0r
        while x < x1r:
            k = fidx(im.px(x, y))
            if k < 0: x += 1; continue
            s = x
            while x < x1r and fidx(im.px(x, y)) == k: x += 1
            if x - s >= minw: runs.setdefault((s, x - 1, k), []).append(y)
            x += 0
    rects = []
    for (a, b, k), ys in runs.items():
        ys = sorted(set(ys))
        for i, top in enumerate(ys):
            for bot in ys[i + 1:]:
                if bot - top < minh: continue
                if all(fidx(im.px(a, y)) == k and fidx(im.px(b, y)) == k for y in range(top, bot + 1)):
                    # hollow frames only (a 1px stroke): just inside each edge is not the same colour along most of it
                    mx, my = (a + b) // 2, (top + bot) // 2
                    inside = [im.px(mx, top + 1), im.px(mx, bot - 1), im.px(a + 1, my), im.px(b - 1, my)]
                    if sum(1 for p in inside if fidx(p) == k) <= 1:
                        rects.append((a, top, b, bot, k))
                    break
    # drop rects that are just the two halves of a thicker line etc.: keep unique
    return sorted(set(rects))


def pad(im, r, bg_tol=30):
    a, t, b, d, k = r
    xs0, xs1, ys0, ys1 = a + 1, b - 1, t + 1, d - 1
    W = xs1 - xs0 + 1
    from collections import Counter
    bgc = Counter(max(im.px(x, y)) for y in range(ys0, ys1 + 1, 3) for x in range(xs0, xs1 + 1, 3)).most_common(1)[0][0]
    # the accent caret is a cursor, not content: it is ignored when measuring a box's padding
    ink = lambda x, y: abs(max(im.px(x, y)) - bgc) > bg_tol and not near(im.px(x, y), TOK["accent"], 40)
    rows = {}; rules = []
    for y in range(ys0, ys1 + 1):
        xs = [x for x in range(xs0, xs1 + 1) if ink(x, y)]
        if len(xs) >= .9 * W: rules.append(y); continue      # a full-width rule splits the box into sections
        if xs: rows[y] = xs
    if not rows: return None
    # sections between rules; each section's content must sit centred in its own section
    edges = [t] + rules + [d]
    secs = []
    for s0, s1 in zip(edges, edges[1:]):
        ys = sorted(y for y in rows if s0 < y < s1)
        if not ys: continue
        lines = []
        for y in ys:
            if lines and y - lines[-1][-1] <= 2: lines[-1].append(y)
            else: lines.append([y])
        first, last = lines[0], lines[-1]
        # a line holding a picture (app icon, thumbnail: off-palette pixels) is measured by its ink box;
        # a text-only line optically: cap top (>=15% of its densest row) and baseline (>=35%)
        pic = lambda L: any(not on_palette(im.px(x, y), tl=12) for y in L for x in rows[y][::2])
        m1 = max(len(rows[y]) for y in first); m2 = max(len(rows[y]) for y in last)
        top = first[0] if pic(first) else next(y for y in first if len(rows[y]) >= .15 * m1)
        base = last[-1] if pic(last) else max(y for y in last if len(rows[y]) >= .35 * m2)
        secs.append((top - s0 - 1, s1 - 1 - base))
    left = min(min(v) for v in rows.values()); right = max(max(v) for v in rows.values())
    return dict(secs=secs, left=left - a - 1, right=b - 1 - right, w=W, h=ys1 - ys0 + 1)

def symmetry_checks(im, name):
    """Rows for the audit: every framed container except whole app windows (flow areas, where content runs
    top-down and the empty space below is not padding; those are held by the terminal cell-grid rule)."""
    out = []
    for r in detect(im):
        a, t, b, d, k = r
        w, h = b - a + 1, d - t + 1
        if w >= 700 or h >= 500: continue
        p = pad(im, r)
        tag = f"box {a},{t} {w}×{h}"
        if not p:
            mx, my = (a + b) // 2, (t + d) // 2
            ringc = im.px(a + 1, my)
            ring = lambda pts: next(i for i, q in enumerate(pts) if not near(im.px(*q), ringc, 12))
            L = ring([(a + 1 + i, my) for i in range(w)]); R = ring([(b - 1 - i, my) for i in range(w)])
            T = ring([(mx, t + 1 + i) for i in range(h)]); B = ring([(mx, d - 1 - i) for i in range(h)])
            out.append((f"{tag}: frame around a picture, even ring", L == R == T == B, f"ring L {L} R {R} T {T} B {B}")); continue
        for i, (tp, bp) in enumerate(p["secs"]):
            sec = f" section {i + 1}/{len(p['secs'])}" if len(p["secs"]) > 1 else ""
            # exact when the spare pixels are even; when odd, a 1px split is the best a pixel grid allows
            odd = (tp + bp) % 2
            ok = (tp == bp) or (odd and abs(tp - bp) == 1)
            out.append((f"{tag}{sec}: top = bottom padding (cap top / baseline)" + (" [odd spare px: ±1]" if odd else ""), ok, f"top {tp}, bottom {bp}"))
        ragged = p["right"] > p["left"] + 16
        if ragged:
            out.append((f"{tag}: left padding (left-aligned, ragged right)", True, f"left {p['left']} (right {p['right']} is ragged text)"))
        else:
            odd = (p["left"] + p["right"]) % 2
            ok = p["left"] == p["right"] or (odd and abs(p["left"] - p["right"]) == 1)
            out.append((f"{tag}: left = right padding" + (" [odd spare px: ±1]" if odd else ""), ok, f"left {p['left']}, right {p['right']}"))
    return out
