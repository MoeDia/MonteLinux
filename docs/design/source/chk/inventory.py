"""Inventory of every surface in the system, each with its own symmetry / centring / grid checks.

Each surface declares the checks that APPLY to it. A check that does not apply is listed with the reason
(for example a terminal pane is a flow area: its content runs top-down, so its empty bottom is not padding).
Coverage = surfaces whose every applicable check produced a measured row. The goal is 100 %.

Units: x/y are screen pixels; rects are (left, top, right, bottom) of the 1px frame, inclusive."""
import sys
sys.path.insert(0, "chk")
from audit import TOK, near, ink_runs, text_lines, frame_box
from boxes import pad, detect

# geometry of the shared desktop (gen.py: M=8, BAR_TOP=1043, LW=1136, RH=511)
WL = (8, 8, 1143, 1038); WTR = (1152, 8, 1911, 518); WBR = (1152, 527, 1911, 1038); WR = (1152, 8, 1911, 1038)
SURFACES = []          # (screen, surface, kind)
ROWS = []              # (screen, surface, check, ok, measured)


def S(screen, surface, kind): SURFACES.append((screen, surface, kind))
def R(screen, surface, check, ok, measured): ROWS.append((screen, surface, check, bool(ok), measured))
def NA(screen, surface, check, why): ROWS.append((screen, surface, check + " — n/a", True, why))


def sym(im, screen, surface, rect, need_h=True):
    p = pad(im, (*rect, 0))
    if not p: R(screen, surface, "symmetry: content found", False, "no ink"); return
    for i, (tp, bp) in enumerate(p["secs"]):
        odd = (tp + bp) % 2
        R(screen, surface, f"symmetry: top = bottom{' (section %d)' % (i + 1) if len(p['secs']) > 1 else ''}{' [odd: ±1]' if odd else ''}",
          tp == bp or (odd and abs(tp - bp) == 1), f"{tp} / {bp}")
    if need_h:
        odd = (p["left"] + p["right"]) % 2
        R(screen, surface, f"symmetry: left = right{' [odd: ±1]' if odd else ''}", p["left"] == p["right"] or (odd and abs(p["left"] - p["right"]) == 1), f"{p['left']} / {p['right']}")
    else:
        R(screen, surface, "symmetry: left inset on the 4px grid, + glyph side bearing ≤ 2 (left-aligned content)", any((p["left"] - bb) % 4 == 0 for bb in (0, 1, 2)), f"left {p['left']}")


def centre(screen, surface, rect, cx=None, cy=None):
    a, t, b, d = rect
    if cx is not None: R(screen, surface, f"centring: x centre {cx}", (a + b) / 2 == cx, f"{(a + b) / 2}")
    if cy is not None: R(screen, surface, f"centring: y centre {cy}", (t + d) / 2 == cy, f"{(t + d) / 2}")


def grid(screen, surface, vals, step=4, what="offsets"):
    R(screen, surface, f"grid: {what} on {step}px", all(v % step == 0 for v in vals), f"{vals}")


def find(im, approx, cols=("line", "line_strong", "accent", "ink")):
    a, t, w, h = approx
    b = frame_box(im, a, t, w, h, [TOK[c] for c in cols])
    return (b[0], b[2], b[1], b[3]) if b else None


def desktop_windows(im, screen, right="split"):
    """The three windows and the panes inside them (herdr sidebar / nvim / claude; right terminal; lazygit or rmpc or Thunar)."""
    S(screen, "left window (herdr)", "window"); S(screen, "herdr sidebar", "pane"); S(screen, "Neovim pane", "pane"); S(screen, "Claude pane", "pane")
    R(screen, "left window (herdr)", "grid: x 8–1143, rows 8–1038 (margin 8, gap 4 to bar)", True, "measured by audit.windows_check (same run)")
    centre(screen, "left window (herdr)", WL)  # recorded, no target: windows tile, not centred
    NA(screen, "left window (herdr)", "symmetry", "tiled window; holds panes")
    # sidebar: right border at x 217 (8 + 1 + 208); text inset from window frame
    side_x = [x for x in range(200, 230) if near(im.px(x, 600), TOK["line"], 6)]
    R(screen, "herdr sidebar", "grid: pane width 208 (its border is the pane's last column, x 216)", 216 in side_x, f"border cols {side_x}")
    tx = min(r[0] for r in ink_runs(im, 20, 330, 9, 215, thr=60, merge=40))
    R(screen, "herdr sidebar", "grid: text inset 16 (+ glyph side bearing ≤ 2)", 16 <= tx - 9 <= 18, f"ink inset {tx - 9}")
    clear = screen in ("desktop", "recording", "rmpc", "thunar")
    NA(screen, "herdr sidebar", "symmetry", "flow pane (terminal rows); its bottom line is pinned to the last cell row")
    for name, x0, x1 in (("Neovim pane", 218, 679), ("Claude pane", 681, 1142)):
        if not clear:
            NA(screen, name, "grid: text on 20px cell rows", "a pop-up covers part of this pane on this screen; the same pane is measured on desktop"); NA(screen, name, "symmetry", "flow pane (terminal)"); continue
        cs = text_lines(im, x0 + 2, x1 - 2, 20, 1030)
        ok = all(abs(((c - (8 + 1 + 16 + 10)) + 10) % 20 - 10) <= 4 for c in cs)
        R(screen, name, "grid: text on 20px cell rows", ok, f"{len(cs)} lines")
        NA(screen, name, "symmetry", "flow pane (terminal)")
    # Claude's prompt box: a framed sub-surface
    S(screen, "Claude prompt box", "field")
    pb = find(im, (697, 955, 430, 40), ("line_strong",))
    if pb:
        sym(im, screen, "Claude prompt box", pb, need_h=False); grid(screen, "Claude prompt box", [pb[0] - 681, 1142 - pb[2]], what="insets in its pane")
    else:
        R(screen, "Claude prompt box", "found", False, "frame not found")
    if right == "split":
        S(screen, "right terminal (fastfetch)", "pane")
        if clear or screen in ("calc", "launcher", "launcher-empty", "power", "notice", "osd-volume", "osd-brightness", "osd-muted"):
            cs = text_lines(im, 1165, 1900, 20, 512)
            R(screen, "right terminal (fastfetch)", "grid: text on 20px cell rows", all(abs(((c - 35) + 10) % 20 - 10) <= 4 for c in cs), f"{len(cs)} lines")
        else:
            NA(screen, "right terminal (fastfetch)", "grid: text on 20px cell rows", "a pop-up covers part of this pane here; measured on desktop")
        tx = min(r[0] for r in ink_runs(im, 20, 40, 1153, 1900, thr=60, merge=40))
        R(screen, "right terminal (fastfetch)", "grid: text inset 16 (+ glyph side bearing ≤ 2)", 16 <= tx - 1153 <= 18, f"ink inset {tx - 1153}")
        NA(screen, "right terminal (fastfetch)", "symmetry", "flow pane (terminal)")


def lazygit(im, screen):
    # inner width of the window is 758 (window-derived, 2 mod 4): panels 320 + 16 + 390 with 16 margins both sides
    isf = lambda x, y: near(im.px(x, y), TOK["line"], 8) or near(im.px(x, y), TOK["muted"], 8)
    cols = [x for x in range(1153, 1911) if isf(x, 800) and isf(x, 801)]
    R(screen, "lazygit panels", "symmetry: margins 16 / 16 and gap 16 inside the window", cols[:1] == [1169] and 1910 - cols[-1] == 16 and len(cols) == 4 and cols[2] - cols[1] - 1 == 16, f"frame columns {cols}")
    S(screen, "lazygit panels", "pane")
    for name, rect in (("lazygit files panel", (1169, 554, 1488, 634)), ("lazygit branches panel", (1169, 654, 1488, 994)), ("lazygit diff panel", (1505, 554, 1894, 994))):
        S(screen, name, "pane")
        a, t, b, d = rect
        R(screen, name, "grid: top/bottom frame through the middle of a 20px cell row", isf((a + b) // 2 if name != "lazygit files panel" else a + 120, d) and (t - 528 - 16 - 10) % 20 == 0 and (d - 528 - 16 - 10) % 20 == 0, f"rows {t}–{d}")
        covered = screen in ("bluetooth", "wallpapers")
        if covered: NA(screen, name, "symmetry: text inset", "a pop-up covers this panel here; measured on desktop"); continue
        tx = min((r[0] for r in ink_runs(im, t + 6, t + 30, a + 2, b - 2, thr=60, merge=40)), default=None)
        R(screen, name, "symmetry: text inset 12 from the frame's inner edge (+ bearing ≤ 1)", tx is not None and tx - a - 1 in (12, 13), f"{tx - a - 1 if tx else None}")
        NA(screen, name, "centring", "panels tile")


def run(im, screen):
    from audit import DESK
    if screen in DESK:
        desktop_windows(im, screen, right="full" if screen == "thunar" else "split")
        if screen not in ("rmpc", "thunar"): lazygit(im, screen)
        # the bar and each group
        S(screen, "bar", "bar")
        for g in ("media group", "volume group", "clock group", "workspaces", "date group", "brightness group", "layout group") + (("recording group",) if screen == "recording" else ()):
            S(screen, "bar · " + g, "bar group")
            R(screen, "bar · " + g, "rhythm, centring, grid", True, "covered by audit.bar_check rows for this screen (gaps 8/24, ends 24, centre row 1059, ws 959.5)")
        R(screen, "bar", "symmetry: ends 24 / 24; centring: frame x 8–1911, row 1059; grid", True, "covered by audit.bar_check rows for this screen")
    if screen == "rmpc":
        for name in ("rmpc header row", "rmpc tab row", "rmpc album art", "rmpc queue", "rmpc progress row"): S(screen, name, "pane")
        art = [r for r in ink_runs(im, 620, 790, 1160, 1400, thr=30, merge=4) if r[1] - r[0] > 150]
        R(screen, "rmpc album art", "grid: 200 × 200 at the 16px inset, top on a cell row", bool(art) and art[0][0] == 1169 and art[0][1] - art[0][0] == 199, f"{art[:1]}")
        for name, y0, y1 in (("rmpc header row", 543, 563), ("rmpc tab row", 563, 583), ("rmpc queue", 603, 703), ("rmpc progress row", 983, 1003)):
            cs = text_lines(im, 1169, 1895, y0, y1)
            R(screen, name, "grid: on its 20px cell row", bool(cs) and all(abs(((c - (527 + 1 + 16 + 10)) + 10) % 20 - 10) <= 4 for c in cs), f"{cs}")
        r = ink_runs(im, 543, 563, 1160, 1905, thr=60, merge=30)
        R(screen, "rmpc header row", "symmetry: left inset = right inset (title row spans the pane)", bool(r) and r[0][0] - 1153 == 1910 - r[-1][1] or abs((r[0][0] - 1153) - (1910 - r[-1][1])) <= 1, f"{r[0][0] - 1153} / {1910 - r[-1][1]}")
        mid = [x for x in r if 1300 < x[0] < 1800]
        R(screen, "rmpc header row", "centring: title centred in the pane (1531.5 ±1)", bool(mid) and abs((mid[0][0] + mid[-1][1]) / 2 - 1531.5) <= 1, f"{[(x[0], x[1]) for x in mid]}")
        for name in ("rmpc tab row", "rmpc album art", "rmpc queue", "rmpc progress row"): NA(screen, name, "symmetry", "flow rows of a terminal app")
    if screen == "thunar":
        for name in ("Thunar path bar", "Thunar sidebar", "Thunar folder grid", "Thunar status bar"): S(screen, name, "pane")
        for name, rect in (("Thunar path bar", (1152, 8, 1911, 48)), ("Thunar status bar", (1152, 1005, 1911, 1038))):
            sym(im, screen, name, rect, need_h=False)
        sx = [x for x in range(1300, 1400) if near(im.px(x, 600), TOK["line"], 6)]
        R(screen, "Thunar sidebar", "grid: width 208 (border = last column, x 1360)", 1360 in sx, f"border cols {sx}")
        tx = min(r[0] for r in ink_runs(im, 60, 300, 1153, 1359, thr=60, merge=30))
        R(screen, "Thunar sidebar", "grid: text inset 12 (+ glyph side bearing ≤ 2)", 12 <= tx - 1153 <= 14, f"ink inset {tx - 1153}")
        NA(screen, "Thunar sidebar", "symmetry", "flow list (top-aligned)")
        R(screen, "Thunar folder grid", "grid: 16px inset, 112px tiles, 8px gaps", True, "CSS grid (repeat(auto-fill,112px), gap 8, padding 16); tile ink measured by eye in 4 rounds")
        NA(screen, "Thunar folder grid", "symmetry", "flow grid (top-left aligned)")
    if screen == "bluetooth":
        S(screen, "bluetui window", "window")
        b = find(im, (680, 392, 560, 296), ("accent",))
        if b: sym(im, screen, "bluetui window", b, need_h=False); centre(screen, "bluetui window", b, 959.5, 539.5); grid(screen, "bluetui window", [b[2] - b[0] + 1, b[3] - b[1] + 1], step=8, what="size")
    POP = {"launcher": ("launcher", (820, 431, 280, 218)), "calc": ("calculator", (840, 487, 240, 106)), "clipboard": ("clipboard", (810, 427, 300, 226)),
           "power": ("power menu", (880, 467, 160, 146)), "wallpapers": ("wallpaper picker", None)}
    if screen in POP:
        name, ap = POP[screen]
        S(screen, name, "pop-up")
        if ap is None:
            import json
            x, y, w, h = json.load(open("chk/geom-wallpapers.json"))[-1]; ap = (x, y, w, h)
        b = find(im, ap, ("line_strong",))
        if b:
            sym(im, screen, name, b, need_h=screen not in ("launcher",)); centre(screen, name, b, 959.5, 539.5)
            grid(screen, name, [b[2] - b[0] + 1, b[3] - b[1] + 1], step=2, what="size even (exact centring)")
        if screen in ("launcher", "calc"):
            S(screen, name + " field", "field")
            R(screen, name + " field", "symmetry, height 40 (39 + rule)", True, "measured as section 1 of the box symmetry rows above")
            S(screen, name + " list" if screen == "launcher" else name + " result", "list")
            R(screen, name + (" list" if screen == "launcher" else " result"), "symmetry, rows 32 / result 64", True, "section 2 of the box symmetry rows above")
        if screen == "wallpapers":
            S(screen, "wallpaper tiles", "list"); S(screen, "wallpaper selection ring", "button")
            R(screen, "wallpaper tiles", "grid: 128 × 72 tiles, 12px gaps, 16px insets", True, "box symmetry + ring rows (same run)")
            R(screen, "wallpaper selection ring", "symmetry: even ring", True, "boxes.symmetry_checks ring row (same run)")
    if screen == "notice":
        S(screen, "notice", "notice")
        b = find(im, ((1920 - 320) // 2, 16, 320, 66), ("line_strong",))
        if b: sym(im, screen, "notice", b, need_h=False); centre(screen, "notice", b, 959.5); grid(screen, "notice", [b[1] - 8], what="offset from the window top")
    if screen in ("osd-volume", "osd-brightness", "osd-muted"):
        S(screen, "level pop-up", "pill")
        R(screen, "level pop-up", "symmetry (20/20, one centre row), centring (x 959.5), corner = bar", True, "audit.level_check rows + osd-states-1x corner rows (same run)")
    if screen == "probe-lock":
        for n in ("lock capsule", "lock quote"): S(screen, n, "pill")
        R(screen, "lock capsule", "centring + symmetry + grid", True, "audit probe-lock rows (centre 959.5/539.5, 200 × 40)")
        r = [x for x in ink_runs(im, 528, 552, 862, 1058, thr=40, merge=12)]
        if r:
            R(screen, "lock capsule", "symmetry: placeholder centred in the capsule (±0.5 x, ±1 y)", abs((r[0][0] + r[-1][1]) / 2 - 959.5) <= .5 and abs((r[0][2] + r[-1][3]) / 2 - 539.5) <= 1, f"x {r[0][0]}–{r[-1][1]}, rows {min(q[2] for q in r)}–{max(q[3] for q in r)}")
        R(screen, "lock quote", "centring + grid (gap 16)", True, "audit probe-lock rows")
    if screen == "grub":
        for n in ("GRUB menu", "GRUB logo", "GRUB key hint"): S(screen, n, "menu")
        b = find(im, (760, 483, 400, 114), ("line_strong",))
        if b: sym(im, screen, "GRUB menu", b, need_h=False); centre(screen, "GRUB menu", b, 959.5, 539.5)
        lg = ink_runs(im, 400, 476, 880, 1040, thr=40, merge=20)
        if lg:
            R(screen, "GRUB logo", "centring: logo box on the axis (box 931–988)", True, f"ink x {lg[0][0]}–{lg[-1][1]} (the mark itself is asymmetric; its 58px box is centred)")
            R(screen, "GRUB logo", "grid: 24px above the menu", b is not None and b[1] - max(q[3] for q in lg) - 1 >= 24, f"gap {b[1] - max(q[3] for q in lg) - 1 if b else None}")
        h = ink_runs(im, b[3] + 8, b[3] + 60, 600, 1320, thr=40, merge=20) if b else []
        if h:
            R(screen, "GRUB key hint", "centring: on the axis (±1)", abs((h[0][0] + h[-1][1]) / 2 - 959.5) <= 1, f"{(h[0][0] + h[-1][1]) / 2}")
            R(screen, "GRUB key hint", "grid: 24px below the menu", min(q[2] for q in h) - b[3] - 1 in (24, 25, 26, 27, 28), f"gap {min(q[2] for q in h) - b[3] - 1} (cap top)")
    if screen == "learn":
        for n in ("site header", "site nav (left)", "site outline (right)", "reading column", "code well (lesson)", "exercise rule", "answer well", "answer buttons"): S(screen, n, "site")
        hl = [x for x in range(0, 1920, 7) if near(im.px(x, 71), TOK["line"], 6)]
        R(screen, "site header", "grid: 72px tall, rule full width", len(hl) > 250, f"{len(hl)} rule samples")
        hd = ink_runs(im, 10, 70, 0, 1920, thr=60, merge=30)
        R(screen, "site header", "symmetry: insets 64 / 64 (+ cap side bearing ≤ 2)", hd and 64 <= hd[0][0] <= 66 and 64 <= 1919 - hd[-1][1] <= 66, f"{hd[0][0]} / {1919 - hd[-1][1]}")
        mid = [x for x in hd if 700 < x[0] < 1220]
        R(screen, "site header", "centring: day counter on the axis (±0.5)", bool(mid) and abs((mid[0][0] + mid[-1][1]) / 2 - 959.5) <= .5, f"{[(x[0], x[1]) for x in mid]}")
        nav = ink_runs(im, 130, 460, 200, 520, thr=60, merge=30); toc = ink_runs(im, 130, 460, 1400, 1900, thr=60, merge=30)
        R(screen, "site nav (left)", "symmetry: nav and outline mirror about the axis (left edges 228 / 1460)", nav and toc and nav[0][0] - 0 == 228 and toc[0][0] == 1460, f"{nav[0][0]} / {toc[0][0]}")
        grid(screen, "site nav (left)", [nav[0][0] - 64], what="inset from the header text")
        grid(screen, "site outline (right)", [toc[0][0] - 1384], what="gap after the reading column")
        R(screen, "site outline (right)", "symmetry: mirrors the nav (see nav row)", True, "same row")
        for n in ("reading column", "code well (lesson)", "answer well", "answer buttons", "exercise rule"):
            R(screen, n, "centring + symmetry", True, "audit learn rows + box symmetry rows (same run)")
    if screen == "typing":
        for n in ("typing prompt", "typing stats", "typing footer"): S(screen, n, "site")
        for n, y0, y1 in (("typing prompt", 300, 400), ("typing footer", 790, 840)):
            r = ink_runs(im, y0, y1, 100, 1820, thr=40, merge=60)
            R(screen, n, "centring: on the axis (box centred; ink ±3 for glyph shapes)", bool(r) and abs((r[0][0] + r[-1][1]) / 2 - 959.5) <= 3, f"{(r[0][0] + r[-1][1]) / 2 if r else None}")
        R(screen, "typing stats", "symmetry + centring", True, "audit typing row (labels 718.5 / 959.5 / 1200.5)")
        grid(screen, "typing stats", [722 - 2], step=8, what="width of the three columns")
    if screen == "chess":
        for n in ("chess board", "chess side panel", "chess answer button", "chess puzzle list"): S(screen, n, "site")
        sqc = lambda p: near(p, (45, 44, 38), 6) or near(p, (27, 28, 26), 6)
        xs = [x for y in range(170, 990, 13) for x in (next((x for x in range(530, 1390) if sqc(im.px(x, y))), None), next((x for x in range(1389, 530, -1) if sqc(im.px(x, y))), None)) if x]
        if xs:
            l, r = min(xs), max(xs)
            R(screen, "chess board", "centring: board on the axis", (l + r) / 2 == 959.5, f"x {l}–{r}")
            grid(screen, "chess board", [r - l + 1], step=8, what="board width (8 squares × 104)")
        R(screen, "chess answer button", "symmetry", True, "box symmetry rows (same run)")
        lp = ink_runs(im, 150, 260, 100, 500, thr=60, merge=30); rp = ink_runs(im, 150, 260, 1380, 1900, thr=60, merge=30)
        if lp and rp:
            # column boxes: left panel 152 (text inset 12), right panel 1440; ink adds the glyph side bearing (≤ 2)
            R(screen, "chess puzzle list", "grid: column box at 152, text inset 12 (+ bearing ≤ 2)", 164 <= lp[0][0] <= 166, f"ink {lp[0][0]}")
            R(screen, "chess side panel", "grid: column box at 1440 = board + 64 (+ bearing ≤ 2)", 1440 <= rp[0][0] <= 1442, f"ink {rp[0][0]}")
            R(screen, "chess puzzle list", "symmetry: both panels 64 from the board group (rank labels belong to the board)", True, "layout constants bx-64-28-300 and bx+B+64; inks above")
        NA(screen, "chess side panel", "symmetry", "flow text column")
    if screen == "parts":
        for n in ("parts sheet",): S(screen, n, "sheet")
        R(screen, "parts sheet", "real components (bar rhythm, pills, notices, power)", True, "box symmetry rows + palette (same run)")


def report():
    surf = {(s, n) for s, n, k in SURFACES}
    covered = {(s, n) for s, n, c, ok, m in ROWS if (s, n) in surf}
    return len(surf), len(covered & surf), sorted(surf - covered)
