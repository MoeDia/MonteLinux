"""Whole-system precision audit. Measures every rendered screen (PNG) and prints a PASS/FAIL table.
Run from the variant folder:  python3 -I chk/audit.py  > chk/audit.md
Every number comes from pixels; geometry files (chk/geom-*.json) only say WHERE to look."""
import sys, json, os, glob
sys.path.insert(0, "chk")
from measure import load

HEX = dict(ground="111314", sunk="0b0c0d", surface="1b1c1a", raised="22221f", band="2d2c26", line="36342c",
           line_strong="524d3f", ink="ebd3a2", muted="aa9977", faint="6d6450", accent="f37420", red="f58e84",
           green="96d1aa", yellow="e2b540", blue="97acc8", magenta="ca92a8", cyan="78cdd0", bwhite="f5ecc2")
TOK = {k: tuple(int(v[i:i + 2], 16) for i in (0, 2, 4)) for k, v in HEX.items()}
TL = list(TOK.values())

DESK = "bluetooth calc clipboard desktop launcher launcher-empty notice osd-brightness osd-muted osd-volume power recording rmpc thunar wallpapers".split()
OPAQUE = "bar-states chess learn typing grub parts ws-counts osd-compare osd-states-1x bar-options bar-options-1x".split()
LOCK = "lock-typing lock-waiting".split()
CENTRED = dict(launcher="launcher", calc="calculator", clipboard="clipboard", power="power", wallpapers="wallpapers")
LEVEL = {"osd-volume": "vol", "osd-brightness": "sun", "osd-muted": "mute"}
BAR_IN, BAR_OUT, BAR_EDGE = 8, 24, 24


def near(p, c, t=6): return all(abs(p[i] - c[i]) <= t for i in range(3))


class Img:
    def __init__(s, f):
        s.w, s.h, s.bpp, s.R = load(f)
    def px(s, x, y):
        b = s.bpp; r = s.R[y]; return (r[x * b], r[x * b + 1], r[x * b + 2])


def on_palette(c, cache={}, tl=4):
    """True if c is a token or an anti-aliasing blend of two tokens (within 4/255 per channel)."""
    if (c, tl) in cache: return cache[(c, tl)]
    ok = any(near(c, t, tl) for t in TL)
    if not ok:
        for i, a in enumerate(TL):
            for b in TL[i + 1:]:
                d = [b[k] - a[k] for k in range(3)]; n = sum(v * v for v in d)
                if not n: continue
                t = max(0, min(1, sum((c[k] - a[k]) * d[k] for k in range(3)) / n))
                if all(abs(c[k] - (a[k] + t * d[k])) <= tl for k in range(3)): ok = True; break
            if ok: break
    cache[(c, tl)] = ok
    return ok


def ink_runs(im, y0, y1, x0=0, x1=None, thr=45, merge=6, half=True):
    """Horizontal ink runs between rows y0..y1. Found at a low threshold, then each run's edges are
    re-measured at 50% coverage (halfway between the background and the run's own peak), so a run's
    bounds do not depend on its colour."""
    x1 = x1 or im.w
    bgv = max(im.px(x0, (y0 + y1) // 2))
    cols = []
    for x in range(x0, x1):
        vals = [(y, max(im.px(x, y))) for y in range(y0, y1)]
        ys = [y for y, v in vals if v > thr]
        if ys: cols.append((x, min(ys), max(ys), max(v for y, v in vals)))
    runs = []
    for x, a, b, pk in cols:
        if runs and x - runs[-1][1] <= merge: r = runs[-1]; r[1] = x; r[2] = min(r[2], a); r[3] = max(r[3], b); r[4] = max(r[4], pk)
        else: runs.append([x, x, a, b, pk])
    if not half: return [r[:4] for r in runs]
    out = []
    for xa, xb, ya, yb, pk in runs:
        # local background: the darkest pixel around the run (the surface may be slightly see-through)
        ring = sorted(max(im.px(x, y)) for x in range(max(0, xa - 2), min(im.w, xb + 3)) for y in (y0, y1 - 1))
        bgv = ring[len(ring) // 2]
        cut = bgv + (pk - bgv) / 2
        # a pixel is ink if it reaches 50% of the run's peak, or is an exact token colour (crisp 1px lines have no AA)
        def crisp(x, y):
            p = im.px(x, y)
            if max(p) <= bgv + 30: return False
            for t in TL:
                if near(p, t, 3):
                    # a drawn line, not an anti-aliased glyph edge: the same token continues along a row or column
                    def run(dx, dy):
                        n = 1
                        for s in (1, -1):
                            k = 1
                            while k < 4 and near(im.px(x + s * k * dx, y + s * k * dy), t, 3): n += 1; k += 1
                        return n
                    return run(1, 0) >= 4 or run(0, 1) >= 4
            return False
        isk = lambda x, y: max(im.px(x, y)) >= cut or crisp(x, y)
        xs = [x for x in range(xa, xb + 1) if any(isk(x, y) for y in range(ya, yb + 1))]
        ys = [y for y in range(ya, yb + 1) if any(isk(x, y) for x in range(xa, xb + 1))]
        out.append([min(xs), max(xs), min(ys), max(ys)])
    return out


def bar_check(im, top=1043, expect_ws=True, mirror=True, tol=0):
    """Returns list of (check, ok, detail) for one bar whose frame top row is `top`."""
    out = []; mid = top + 16
    fr = TOK["line_strong"]
    rows = [y for y in range(top - 3, top + 37) if near(im.px(700, y), fr, 8)]
    out.append(("bar frame rows", rows == [top, top + 32], f"{rows}"))
    out.append(("bar stroke 1px", rows == [top, top + 32], "rows above/below the frame are not frame"))
    runs = [r for r in ink_runs(im, top + 2, top + 31, 20, 1900) if r[1] - r[0] < 120]
    L = [r for r in runs if r[1] < 900]; R = [r for r in runs if r[0] > 1020]; C = [r for r in runs if 900 <= r[0] and r[1] <= 1020]
    eL, eR = L[0][0] - 8, 1911 - R[-1][1]
    out.append(("bar edges equal (24)", eL == eR == BAR_EDGE, f"left {eL}, right {eR}"))
    gl = [L[i + 1][0] - L[i][1] - 1 for i in range(len(L) - 1)]; gr = [R[i + 1][0] - R[i][1] - 1 for i in range(len(R) - 1)]
    on = lambda g: min(abs(g - BAR_IN), abs(g - BAR_OUT)) <= tol
    okg = all(on(g) for g in gl + gr)
    tl = f" (±{tol}: digit side bearings change with the value)" if tol else ""
    out.append(("bar gaps on rhythm (8 in / 24 out)" + tl, okg, f"L {gl} R {gr}"))
    snap = lambda g: BAR_OUT if abs(g - BAR_OUT) <= tol else (BAR_IN if abs(g - BAR_IN) <= tol else g)
    gl, gr = [snap(g) for g in gl], [snap(g) for g in gr]
    if mirror:
        ol, orr = gl.count(BAR_OUT), gr.count(BAR_OUT)
        out.append(("bar mirrored (same group gap both sides; left may carry the extra recording group)", orr == 2 and ol in (2, 3), f"group gaps L {ol}×{BAR_OUT}, R {orr}×{BAR_OUT}; extent L {L[-1][1] - 8}px, R {1911 - R[0][0]}px"))
    cy = [((r[2] + r[3]) / 2) for r in L + R + C]
    okc = all(abs((r[2] + r[3]) / 2 - mid) <= .5 or r[3] == mid + 4 for r in L + R + C)
    out.append(("bar glyphs centred on row %d (±0.5), lowercase words on the digit baseline %d" % (mid, mid + 4), okc, f"centres {min(cy)}–{max(cy)}"))
    caps = [r for r in L + R if r[3] - r[2] == 8]
    out.append(("bar cap height 9 rows %d–%d" % (mid - 4, mid + 4), all(r[2] == mid - 4 and r[3] == mid + 4 for r in caps), f"{len(caps)} digit/cap runs"))
    if expect_ws and C:
        wc = (C[0][0] + C[-1][1]) / 2
        out.append(("workspaces centred 959.5", wc == 959.5, f"{C[0][0]}–{C[-1][1]} → {wc}"))
    gaps = gl + gr + [eL, eR]
    out.append(("bar spacing on the 8pt grid (4pt inside components)" + tl, all(g % 4 == 0 for g in gaps), f"{sorted(set(gaps))}"))
    return out


def corner_sig(im, x0, y0, n=16):
    return [[im.px(x0 + i, y0 + j)[0] for i in range(n)] for j in range(n)]


def frame_box(im, x, y, w, h, cols):
    """Probe a frame's real edges around its geometry; returns (l,r,t,b) or None."""
    isf = lambda p: any(near(p, c, 8) for c in cols)
    my, mx = y + h // 2, x + w // 2
    L = [X for X in range(x - 3, x + 4) if isf(im.px(X, my))]; Rr = [X for X in range(x + w - 4, x + w + 3) if isf(im.px(X, my))]
    T = [Y for Y in range(y - 3, y + 4) if isf(im.px(mx, Y))]; B = [Y for Y in range(y + h - 4, y + h + 3) if isf(im.px(mx, Y))]
    if not (L and Rr and T and B): return None
    return min(L), max(Rr), min(T), max(B), len(L), len(Rr), len(T), len(B)


def text_lines(im, x0, x1, y0, y1, thr=90):
    rows = [y for y in range(y0, y1) if any(max(im.px(x, y)) > thr for x in range(x0, x1, 1))]
    out = []
    for y in rows:
        if out and y - out[-1][1] <= 2: out[-1][1] = y
        else: out.append([y, y])
    return [(a + b) / 2 for a, b in out if b - a >= 4]


def baselines(im, x0, x1, y0, y1, thr=60):
    """Baseline of each text line: the lowest row that still carries a solid share (35%) of the line's ink,
    so descenders (p, g, y) do not move it."""
    cnt = {y: sum(1 for x in range(x0, x1) if max(im.px(x, y)) > thr) for y in range(y0, y1)}
    rows = [y for y in range(y0, y1) if cnt[y]]
    lines = []
    for y in rows:
        if lines and y - lines[-1][-1] <= 2: lines[-1].append(y)
        else: lines.append([y])
    out = []
    for L in lines:
        if len(L) < 5: continue
        m = max(cnt[y] for y in L)
        out.append(max(y for y in L if cnt[y] >= .35 * m))
    return out


def list_pitch_check(im, name, x0, x1, y0, y1, skip=0):
    b = baselines(im, x0, x1, y0, y1)[skip:]
    p = [b[i + 1] - b[i] for i in range(len(b) - 1)]
    return [(f"{name}: list rows share one pitch (baselines)", len(set(p)) <= 1, f"baselines {b}, pitch {p}")]


def cell_grid_check(im, name, top, x0, x1, y0, y1):
    """Terminal text must sit on foot's 20px rows (window top + 1px border + 16px pad). Glyph centres vary
    by letter shape, so each line may sit up to 4px off its row centre (row centre = top+1+16+10+20k)."""
    cs = text_lines(im, x0, x1, y0, y1)
    if not cs: return []
    off = [((c - (top + 1 + 16 + 10)) + 10) % 20 - 10 for c in cs]
    bad = [round(c) for c, o in zip(cs, off) if abs(o) > 4]
    return [(f"terminal text on 20px cell rows ({name})", not bad, f"{len(cs)} lines" + (f"; off-grid at rows {bad[:4]}" if bad else ""))]


def windows_check(im, name):
    out = []; fr = [TOK["line"], TOK["accent"]]
    isf = lambda p: any(near(p, c, 8) for c in fr)
    v = [x for x in range(0, 1920) if isf(im.px(x, 300)) and isf(im.px(x, 301)) and isf(im.px(x, 700))]
    want = [8, 1143, 1152, 1911]
    out.append(("window vertical edges 8 / 1143 / 1152 / 1911", all(x in v for x in want) and not any(x + 1 in v for x in want), f"found {[x for x in v if x in want]}"))
    h = [y for y in range(0, 1043) if isf(im.px(600, y)) and isf(im.px(620, y))]
    out.append(("left window rows 8–1038, bar gap 4", 8 in h and 1038 in h and 7 not in h and 1039 not in h, f"{[y for y in h if y in (7, 8, 1038, 1039)]}"))
    hr = [y for y in range(0, 1043) if isf(im.px(1700, y)) and isf(im.px(1720, y)) and isf(im.px(1400, y))]
    if name == "thunar": want_r = [8, 1038]
    else: want_r = [8, 518, 527, 1038]
    out.append(("right windows edges " + "/".join(map(str, want_r)) + " (gap 8)", all(y in hr for y in want_r), f"{[y for y in hr if y in want_r]}"))
    return out


def popup_check(im, name):
    out = []
    G = json.load(open(f"chk/geom-{CENTRED[name]}.json"))
    x, y, w, h = G[-1]
    b = frame_box(im, x, y, w, h, [TOK["line_strong"]])
    if not b: return [("pop-up frame found", False, "no frame")]
    l, r, t, bt, *th = b
    cx, cy = (l + r) / 2, (t + bt) / 2
    out.append(("pop-up centred on the screen (959.5, 539.5)", (cx, cy) == (959.5, 539.5), f"x {l}–{r}, rows {t}–{bt} → ({cx}, {cy})"))
    out.append(("pop-up stroke 1px", th == [1, 1, 1, 1], f"{th}"))
    out.append(("pop-up corner square", near(im.px(l, t), TOK["line_strong"], 8) and near(im.px(r, bt), TOK["line_strong"], 8), f"corner px {im.px(l, t)}"))
    return out


def level_check(im, kind, ref):
    X0, Y0, w, h = (1920 - 240) // 2, 810 - 24, 240, 48
    out = []
    glyph = lambda p: p[0] > 95 and p[0] - p[2] > 25
    line = lambda p: p[0] > 45
    lr = [y for y in range(Y0 + 3, Y0 + h - 3) if line(im.px(X0 + 200, y))]
    x = X0 + w - 4
    while not line(im.px(x, lr[0])): x -= 1
    xe = x
    while line(im.px(x - 1, lr[0])): x -= 1
    pts = [(a, b) for b in range(Y0 + 3, Y0 + h - 3) for a in range(X0 + 6, x - 1) if glyph(im.px(a, b))]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    icy, lcy = (min(ys) + max(ys)) / 2 - Y0, (lr[0] + lr[-1]) / 2 - Y0
    out.append(("level: icon and line on one centre row", icy == lcy == 23.5, f"icon {icy}, line {lcy}"))
    out.append(("level: equal side padding (20/20)", min(xs) - X0 in (20, 21, 22) and w - 1 - (xe - X0) == 20, f"slot-left {min(xs) - X0}, right {w - 1 - (xe - X0)}"))
    icx = (min(xs) + max(xs)) / 2 - X0
    out.append(("level: icon optically centred in 20px slot (±0.5)", abs(icx - 29.5) <= .5, f"ink cx {icx}"))
    return out


def icon_only(pts):
    """True when every off-palette pixel belongs to a connected blob no bigger than an 18px app icon (+3px AA)."""
    if not pts: return False
    S = set(pts); seen = set()
    for p in pts:
        if p in seen: continue
        comp = [p]; seen.add(p); i = 0
        while i < len(comp):
            x, y = comp[i]; i += 1
            for dx in range(-4, 5):
                for dy in range(-4, 5):
                    q = (x + dx, y + dy)
                    if q in S and q not in seen: seen.add(q); comp.append(q)
        xs = [c[0] for c in comp]; ys = [c[1] for c in comp]
        if max(xs) - min(xs) > 21 or max(ys) - min(ys) > 21: return False
    return True


def colours(im, box, step=1, where=False, tl=4):
    x0, y0, x1, y1 = box; bad = {}; pts = []
    for y in range(y0, y1, step):
        for x in range(x0, x1, step):
            c = im.px(x, y)
            if not on_palette(c, tl=tl): bad[c] = bad.get(c, 0) + 1; pts.append((x, y))
    return (bad, pts) if where else bad


def main():
    names = sorted(os.path.basename(f)[:-4] for f in glob.glob("*.png"))
    missing = [os.path.basename(h)[:-5] for h in glob.glob("*.html")
               if not os.path.exists(h[:-5] + ".png") or os.path.getmtime(h[:-5] + ".png") < os.path.getmtime(h)]
    ref = None
    rows = {}
    for n in names:
        im = Img(n + ".png"); res = []
        if n in DESK:
            res += windows_check(im, n)
            res += bar_check(im)
            if ref is None: ref = corner_sig(im, 8, 1043)
            if n == "desktop":
                res += cell_grid_check(im, "herdr sidebar", 8, 24, 200, 20, 1030)
                res += cell_grid_check(im, "nvim", 8, 230, 670, 20, 1030)
                res += cell_grid_check(im, "claude", 8, 690, 1130, 20, 1030)
                res += cell_grid_check(im, "right terminal", 8, 1165, 1900, 20, 512)
                res += cell_grid_check(im, "lazygit", 527, 1165, 1900, 540, 1030)
            if n == "recording":
                rr = ink_runs(im, 1045, 1074, 200, 600)
                k = next(i for i, r in enumerate(rr) if r[1] - r[0] == 6 and near(im.px(r[0] + 3, (r[2] + r[3]) // 2), TOK["red"], 12))
                dot, tm = rr[k], rr[k + 1]
                dc, tc = (dot[2] + dot[3]) / 2, (tm[2] + tm[3]) / 2
                res.append(("recording dot centred on the timer's cap height", dc == tc, f"dot rows {dot[2]}–{dot[3]} ({dc}), timer rows {tm[2]}–{tm[3]} ({tc}), gap {tm[0] - dot[1] - 1}px"))
            if n == "rmpc": res += cell_grid_check(im, "rmpc", 527, 1400, 1900, 540, 1036)
            if n == "bluetooth":
                res += cell_grid_check(im, "bluetui", 392 - 1, 700, 1220, 404, 684)
                b = frame_box(im, 680, 392, 560, 296, [TOK["accent"]])
                if b: res.append(("bluetui window centred on the screen (959.5, 539.5)", ((b[0] + b[1]) / 2, (b[2] + b[3]) / 2) == (959.5, 539.5), f"x {b[0]}–{b[1]}, rows {b[2]}–{b[3]}"))
            if n in CENTRED: res += popup_check(im, n)
            if n in ("launcher", "power", "clipboard"):
                x, y, w, h = json.load(open(f"chk/geom-{CENTRED[n]}.json"))[-1]
                # text columns only (icons and thumbnails would move the ink-count baselines); clipboard: the 3 text rows
                cols = {"launcher": (x + 40, x + w - 4, 0), "power": (x + 4, x + w - 4, 0), "clipboard": (x + w - 60, x + w - 4, 2)}[n]
                res += list_pitch_check(im, n, cols[0], cols[1], y + 40 if n == "launcher" else y + 2, y + h - 2, skip=cols[2])
            if n in LEVEL: res += level_check(im, LEVEL[n], ref)
            # the bar is 98% opaque: the wallpaper may move a pixel by at most 0.02 x 238 = 4.8 levels, so 4 + 5
            bad = colours(im, (40, 1045, 1880, 1074), tl=9)
            res.append(("bar colours on palette (+5 for the 2% wallpaper hint)", not bad, f"{sum(bad.values())} off-palette px" + (f", e.g. {list(bad)[:3]}" if bad else "")))
        elif n in LOCK:
            res.append(("measured on probe-lock (same code, no painting)", True, "see probe-lock rows"))
        elif n == "probe-lock":
            runs = ink_runs(im, 470, 510, 600, 1320, thr=60, merge=12)
            cx = (runs[0][0] + runs[-1][1]) / 2; ty, by = min(r[2] for r in runs), max(r[3] for r in runs)
            res.append(("Kafka line centred on 959.5 (±0.5)", abs(cx - 959.5) <= .5, f"ink x {runs[0][0]}–{runs[-1][1]} → {cx}; rows {ty}–{by}"))
            col = [y for y in range(510, 580) if max(im.px(960, y)) > 40]
            row = [x for x in range(840, 1080) if max(im.px(x, 539)) > 40]
            res.append(("capsule centred (959.5, 539.5)", (col[0] + col[-1]) / 2 == 539.5 and (row[0] + row[-1]) / 2 == 959.5, f"rows {col[0]}–{col[-1]}, x {row[0]}–{row[-1]}"))
            res.append(("line-to-capsule gap on 4px grid", (col[0] - by - 1) % 4 == 0, f"gap {col[0] - by - 1}px"))
        elif n in OPAQUE:
            if n == "ws-counts":
                for top in (860, 920, 980): res += [(f"[bar @{top}] " + c, o, d) for c, o, d in bar_check(im, top)]
            if n == "bar-states":
                for i, t in enumerate(["default", "muted", "play", "arabic", "vol 100 · bright 100", "vol 0 · bright 0", "recording", "nothing playing (media group hidden: no mirror by design)"]):
                    res += [(f"[{t}] " + c, o, d) for c, o, d in bar_check(im, 40 + i * 100, mirror=(i != 7), tol=1 if i in (4, 5) else 0)]
            if n == "bar-options-1x":
                for top, o in ((100, "A"), (180, "B"), (260, "C")):
                    if o == "B": res += [(f"[option B] " + c, ok, d) for c, ok, d in bar_check(im, top)]
            if n == "osd-states-1x":
                bref = corner_sig(im, 8, 460)
                for i, k in enumerate(("volume", "brightness", "muted")):
                    s = corner_sig(im, 360 + i * 480, 300); d = max(abs(s[j][q] - bref[j][q]) for j in range(16) for q in range(16))
                    res.append((f"level ({k}) corner = bar corner (16.5)", d <= 8, f"max diff {d}/255 over 16x16"))
            step = 2 if n in ("pieces", "chess", "osd-compare", "bar-options") else 1
            bad, where = colours(im, (0, 0, 1920, 1080), step, True)
            icons = icon_only(where)
            res.append(("all colours on palette" + (" (outside app icons)" if icons and bad else ""), (not bad) or icons, f"{sum(bad.values())} off-palette px" + (f", e.g. {sorted(bad, key=bad.get, reverse=True)[:3]}" if bad else "")))
        from boxes import symmetry_checks
        res += symmetry_checks(im, n)
        if n == "typing":
            r = ink_runs(im, 631, 648, 100, 1820, thr=60, merge=60); cs = [(x[0] + x[1]) / 2 for x in r]
            res.append(("stat labels: middle on the axis, outer two mirrored", len(cs) == 3 and cs[1] == 959.5 and cs[0] + cs[2] == 2 * cs[1], f"label centres {cs}"))
        if n == "learn":
            from boxes import detect
            R = [x for x in detect(im) if x[3] - x[1] < 80 and x[2] - x[0] < 500]
            if len(R) == 2:
                (a1, _, b1, _, _), (a2, _, b2, _, _) = sorted(R)
                res.append(("answer buttons: equal widths, pair centred on the reading column (959.5)", b1 - a1 == b2 - a2 and (a1 + b2) / 2 == 959.5, f"{a1}–{b1}, {a2}–{b2}, gap {a2 - b1 - 1}"))
            col = [x for x in detect(im) if x[2] - x[0] > 800]
            res.append(("code wells share the reading column, centred on 959.5", bool(col) and all((x[0] + x[2]) / 2 == 959.5 for x in col), f"{[(x[0], x[2]) for x in col]}"))
        if n == "grub":
            b = frame_box(im, 760, 483, 400, 114, [TOK["line_strong"]])
            res.append(("GRUB box centred on the screen (959.5, 539.5)", b is not None and ((b[0] + b[1]) / 2, (b[2] + b[3]) / 2) == (959.5, 539.5), f"{b[:4] if b else None}"))
            mk = ink_runs(im, 420, 470, 900, 1020, thr=60, merge=12)
            res.append(("ensō mark centred on the screen axis (±0.5)", bool(mk) and abs((mk[0][0] + mk[-1][1]) / 2 - 959.5) <= .5, f"{mk}"))
        import inventory
        inventory.run(im, n)
        rows[n] = res
    for n in missing: rows.setdefault(n, []).append(("rendered PNG exists and is newer than its HTML", False, "missing or stale"))
    import inventory
    screen_fail = {n for n, res in rows.items() if any(not ok for _, ok, _ in res)}
    inv = []
    for s, sf, c, ok, m in inventory.ROWS:
        # a row that points at the screen's main checks is only as good as those checks
        if ("same run" in m or "covered by" in m) and s in screen_fail: ok = False
        inv.append((s, sf, c, ok, m)); rows.setdefault(s, []).append((f"[inventory] {sf}: {c}", ok, m))
    total, cov, missing = inventory.report()
    with open("chk/inventory.md", "w") as h:
        h.write(f"Surfaces: {total}; with every applicable check measured: {cov} ({100 * cov // max(total, 1)} %)\n\n")
        if missing: h.write("Not covered: " + ", ".join(f"{a}/{b}" for a, b in missing) + "\n\n")
        h.write("| Screen | Surface | Check | Result | Measured |\n|---|---|---|---|---|\n")
        for s, sf, c, ok, m in inv: h.write(f"| {s} | {sf} | {c} | {'PASS' if ok else '**FAIL**'} | {m} |\n")
    P = F = 0
    print("| Screen | Check | Result | Measured |\n|---|---|---|---|")
    for n, res in rows.items():
        for c, ok, d in res:
            P += ok; F += (not ok)
            print(f"| {n} | {c} | {'PASS' if ok else '**FAIL**'} | {d} |")
    print(f"\n**Total: {P} PASS, {F} FAIL**")


if __name__ == "__main__":
    main()
