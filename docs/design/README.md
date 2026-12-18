# Design reference

The single reference the build follows. Real screens are measured against the numbers below. Decisions and their reasons are in `../decisions.md`.

Screen size is 1920 × 1080 at scale 1. All values are pixels.

## 1. The system grammar
Every surface is built from these few parts, used the same way everywhere. A new surface picks its parts from this list; it never invents a new one.

| Part | Looks like | Used for |
|---|---|---|
| **Strip** | square, 1 px `line-strong`, opaque ground | what is always there or speaks for it: the bar, the level pop-up, the lock field, the site header |
| **Pop-up** | square, 1 px `line-strong`, opaque ground, centred on the screen | anything summoned: rofi menus, the calculator, clipboard, power, the boot menu |
| **Window** | square, 1 px `line`; `accent` while focused | apps: terminals, editors, Thunar, the site's code examples |
| **Notice** | square, 320 wide, 1 px `line-strong`; `red` when critical | messages that arrive on their own |
| **List** | rows 32, text `muted`, no boxes; the chosen row `accent`, weight 500 | every list: menus, Thunar's sidebar, the boot menu, the site's nav, rmpc, btop, lazygit |
| **Level** | the icon, the number, a 2 px line filled to the level | volume and brightness, in the bar and the pop-up alike |
| **Marks** | numerals (letters for days) in Plex Mono 13/500, 18 apart; the current one `ink` between 1 px `accent` brackets (16 × 13, 3 px ticks); with content `muted`; empty `faint` | workspaces, and the site's week |
| **Label** | small caps 11/500, tracking 0.16em, `muted` | group headings everywhere |
| **Focus** | 1 px `accent` frame, offset 3 | keyboard focus wherever there is no list or caret |

**Colour has one meaning each:**
- `accent` green means **here, active or matching**: the focused window or panel, the chosen item, anything under the pointer, the active workspace, today, the caret, the selected chess piece; a level's fill and a notice's progress; music while it plays; letters that match what you type, the matching bracket, shortcut letters; finished lessons' dots; the prompt's folder and fastfetch's labels beside the logo. Nothing else is green.
- `red` means **live or wrong**: recording, a critical notice, a typo, a failed command.
- `ink` is content; `muted` is secondary; `faint` is inactive or waiting.
- Void's logo greens appear only in Void's logo and in the PC's lights.
- **Scope:** the grammar governs the interface (frames, bars, menus, chosen items). Text inside a terminal uses the terminal's 16 colours, where green keeps the terminal convention of added or OK (diffs, strings, success); terminal apps' own chrome still follows the grammar (the chosen line green, frames `line`, square corners).

**Also everywhere:**
- **Calm:** pitch-black ground, light grey text, one Void green.
- **Stock apps only:** every surface comes from a stock Void package, configured. No patches.
- **Everything on the grid:** placement on 8; padding and inner elements on 4 (Material Design spacing methods, see §4); terminal text on foot's 20 px rows.
- **Symmetric boxes:** padding is equal top and bottom, and left and right. Text is measured optically, from cap top and from baseline.
- **No animation.**

## 2. Colour tokens
| Token | Hex | Use |
|---|---|---|
| ground | `#000000` | every surface background |
| surface | `#1a1a1a` | chess light squares |
| band | `#2a2a2a` | chess dark squares |
| line | `#333333` | window frames (unfocused), pane rules, level-line track |
| line-strong | `#4a4a4a` | bar frame, pop-up frames, inactive slider tracks |
| ink | `#cccccc` | primary text |
| muted | `#8f8f8f` | secondary text, small caps, the lock quote |
| faint | `#727272` | hints, inactive items, muted level |
| accent (Void dark-mode green) | `#62b086` | here, active or matching (rule below) |
| bwhite | `#eeeeee` | terminal bright white; lesson body text and inline code on the learning site |

**Terminal ANSI colours** (terminal only): red `#f58e84`, green `#62b086`, yellow `#e2b540`, blue `#97acc8`, magenta `#ca92a8`, cyan `#78cdd0`.

**Red** is also the recording square and timer, because it means "live", not "here".

**Contrast** (WCAG 2.2, on pitch-black ground): ink 13.08, muted 6.49, faint 4.37, accent 8.07. Surfaces are opaque, so these hold everywhere.

## 3. Type
| Family | Where | Package |
|---|---|---|
| IBM Plex Sans | interface: pop-ups, GRUB, notices, lock, site | `font-ibm-plex-sans` (verify name) |
| IBM Plex Mono 13 / 500 | the bar | `font-ibm-plex-mono` (verify name) |
| Fira Mono 13 | every terminal (foot) | `font-fira-otf` |
| IBM Plex Sans Arabic | the ع layout label | `font-ibm-plex-sans-arabic` (verify name) |

**Scale:**

| Size | Use |
|---|---|
| 11 | small caps: weight 500, letter-spacing 0.16em, `muted` |
| 13 | secondary text, the bar, terminals |
| 14 | pop-up rows and fields |
| 15 | the lock quote |
| 17 | site body and menu rows |
| 20 | site lead |
| 24 | the calculator result |
| 48 | site title |
| 56 | typing figures |

**Weights:** 400, and 500 for the chosen item.

**Optical rules:**
- Plex Sans capitals sit 1 px low in a centred line, so row text is lifted 1 px.
- A centred caps label carries `padding-left: 0.16em` to balance its trailing letter-spacing.

## 4. Spacing, radii, strokes, opacity
- **Standard:** Material Design 2, "Spacing methods" (https://m2.material.io/design/layout/spacing-methods.html, read 17 Dec 2026):
  - "All components align to an 8dp square baseline grid";
  - "Icons, type, and some elements within components can align to a 4dp grid";
  - padding "in increments of 8dp or 4dp".
- **Scale:** 4, 8, 12, 16, 20, 24, 32, 40, 48, 56, 64.
- **Window gap and outer margin:** 8.
- **Bar to screen edge and bar to windows:** 4. This is the one agreed exception to the 8 rule.
- **Strokes:** every frame and rule is 1 px.
- **Radii:** none. Every corner is square (0): frames, marks, fields, buttons, pop-ups, windows.
- **Opacity:** every surface is opaque pitch black. The one exception is the terminal (foot, 98 %), so a hint of the wallpaper shows behind text.
- **Centring:** pop-ups centre on the screen, not the window area, which is rofi's default `location: center`. Sizes are even, so centres land exactly on (959.5, 539.5).

## 5. The shape rule and the accent rule
- **Shape:** one shape everywhere, the box: square corners on every frame, mark, field and button, so every edge lines up with every other (18 Dec 2026).
- **Accent:** green appears only for "here, active or matching" (§1).

## 6. Surfaces
Each subsection: what it looks like, its measurements, then the stock app and keys that make it.

### 6.1 Bar (Waybar)
- **Frame:** x 8–1911, rows 1043–1075 (33 tall), square corners, 1 px `line-strong`, opaque ground. 4 px to the screen edge, 4 px to the windows.
- **Text:** IBM Plex Mono 13/500. Every glyph is centred on row 1059 (±0.5); digits and capitals span rows 1055–1063.
- **Groups**, mirrored around the centre (left reads outer → inner, right reads inner → outer):

  | Left | Centre | Right |
  |---|---|---|
  | pause / play | workspaces | date `Wed 16/12` |
  | speaker icon, volume `40`, line | | sun icon, brightness `60`, line |
  | clock `9:41:07 PM` (seconds in `muted`) | | layout `EN ع` (active in ink, other in `faint`) |
  | while recording: ● `0:42` in red | | |

- **Rhythm:** 8 between items inside a group, 24 between groups, 24 from each end to the first and last ink.
- **Level groups:** the pop-up in miniature, for both volume and brightness: its icon at 18 px (the speaker 9 px tall, like the capitals; strokes about 1.2 px), the number, then the pop-up's line at 24 × 2 (a `line-strong` track filled in accent to the level; faint while muted). Icon, number and line share the text's centre row.
- **Recording:** a red `■` centred on the timer's cap height (row 1059), 8 from the timer. It is its own group, right of the clock. The workspaces stay at 959.5 because the centre column is independent.
- **States:**
  - **Muted:** the crossed speaker, the number and the line's fill all `faint`, as in the pop-up.
  - **Nothing playing:** the media group is hidden.
  - **Arabic layout:** ع lit, EN `faint`.
  - All 8 states keep the rhythm. Volume 0 and 100 may sit ±1 from it, because of the digits' side bearings.
- **Optical corrections:** text sits in whole-pixel boxes (Plex Mono advance 7.8); a pair of glyphs may need a 1–3 px nudge to look centred.
- **Make it:**
  - `waybar` config: `modules-left` media, pulseaudio, clock, custom/recording; `modules-center` sway/workspaces; `modules-right` clock (date), backlight, sway/language.
  - CSS: `window#waybar { background: transparent; }` and `.modules … { … }`. The bar box gets `background: #000000; border: 1px solid #4a4a4a; border-radius: 0; margin: 0 8px 4px;`.
  - Group margins 24, item spacing 8.
  - Recording is a `custom` module fed by a script that watches `wf-recorder`.

### 6.2 Workspaces
- **Marks (owner, 18 Dec 2026: "bracketed"):** the workspace numbers, 18 apart, each in a 16 px slot. Here is `ink` between 1 px `accent` brackets, 13 tall with 3 px ticks, centred on row 1059; with windows `muted`; empty `faint`; urgent `red`. Every slot keeps the brackets' room, so nothing moves when the focus does.
- **Pitch:** 18 (16 + 2), an even step. The group stays centred on 959.5 with any count (measured with 3, 4 and 6 workspaces).
- **Make it:** Waybar `sway/workspaces`, `"persistent-workspaces": {"1": [], "2": [], "3": []}`. Workspaces 4 and up appear only while they exist. `format: "{name}"`; the brackets are six 1 px `linear-gradient` layers on `.focused` (GTK CSS has no `::before`, and the `focused` icon would replace the number).

### 6.3 Windows (sway)
- **Layout:** left x 8–1143; right column x 1152–1911, split at rows 518 / 527. Rows 8–1038.
- **Frames:** 1 px, `line`; the focused window is accent.
- **Make it:** `gaps inner 8`, `gaps outer 0`, `default_border pixel 1`, `client.focused #62b086 …`, `client.unfocused #333333 …`. Floating pop-ups use `move absolute position center`.

### 6.4 Launcher (rofi)
- **Box:** 280 × 218, centred, 1 px `line-strong`, square.
- **Field:** 40 tall (39 + a 1 px `line` rule). Placeholder "what now?"; the caret is accent.
- **List:** padding 8 top and bottom, 12 at the sides. Rows 32; Papirus icon 18 px with a 12 gap. The chosen row is accent green, with no background.
- **Measured:** field 11/12 (odd ±1); list 16/17.
- **Make it:** `rofi -show drun`, rasi theme: `window { width: 280px; border: 1px; border-color: #4a4a4a; border-radius: 0; background-color: #000000; location: center; }`, `entry { placeholder: "what now?"; }`, `element { padding: 0 12px; spacing: 12px; }`, `element-icon { size: 18px; }`, `listview { lines: 5; padding: 8px 0; }`.

### 6.5 Calculator
- **Box:** 240 × 106. Centred field; result 24 px Plex Mono with `AED` in 13.
- **The text alone is centred;** the caret hangs after it. Measured 14/14, 24/24, 61/61.
- **Make it:** rofi with `rofi-calc` or a script mode (verify the package); `horizontal-align: 0.5` on the entry.

### 6.6 Clipboard
- **Box:** 300 × 226. Picture rows 56 with 64 × 36 thumbnails; text rows 32; time right-aligned in `faint` mono.
- **Make it:** `cliphist list | rofi -dmenu` with a thumbnail helper script. Same theme as the launcher.

### 6.7 Power menu
- **Box:** 160 × 146. Four centred rows of 32: Lock, Sleep, Restart, Power off. Opened with Super+Shift+E.
- **Make it:** rofi `-dmenu` script, `element-text { horizontal-align: 0.5; }`.

### 6.8 Bluetooth
- **Window:** bluetui in a floating foot window, 560 × 296, accent frame, centred on the screen.
- **Make it:** sway `for_window [app_id="bluetui"] floating enable, resize set 560 296, move absolute position center`. foot `pad` gives 15 top and 19 bottom, so the cell text is optically centred (see §8).

### 6.9 Notices
- **Box:** 320 wide, 16 from the screen's top and right edges (fnott places notices only in corners or the middle; owner chose top-right). Padding 12 / 16. Title 14/500, body 13 `muted`.
- **Frames:** normal is `line-strong`; critical is `red`.
- **Make it:** fnott: `anchor=top-right`, `edge-margin-vertical=16`, `edge-margin-horizontal=16`, `min-width=320`, `max-width=320`, `border-size=1`, `border-radius=0`, `padding-vertical=12`, `padding-horizontal=16`, `background=000000fa`, `border-color=4a4a4aff`. Critical uses `border-color=f58e84ff`.

### 6.10 Level pop-ups (volume, brightness, muted)
- **Shape:** 240 × 48, square corners, 1 px `line-strong`, like the bar.
- **Layout:** the icon in a 20 px slot at x 20–39, then a 16 gap, then a 2 px line at x 56–219, ending 20 from the right edge. Icon centre and line centre share row 23.5.
- **States:**
  - volume: ink icon, accent fill;
  - brightness: the sun icon in ink, accent fill;
  - muted: the crossed speaker and fill in `faint`.
- **The picture method:** a script draws every pop-up as a PNG once: frame, icon and line, in **5 % steps**, with `rsvg-convert` from `librsvg-utils`. eww shows the picture as an overlay that never takes focus, opened fresh for each change (`eww open level --arg picture=<png> --duration 1s`), 240 × 48, centred across, its bottom edge 209 above the bar's reserved area, which eww measures from (rows 786–833).
- **Icons:** `home/.local/share/levels/vol.svg`, `sun.svg`, `mute.svg`.

### 6.11 Lock (gtklock 5)
- **Background:** the wallpaper, dimmed by ground at 50 %.
- **Field:** 200 × 40, square corners, centred at (959.5, 539.5). The frame is ink at 22 % while waiting and accent at 85 % while typing. Password dots are `*`, 22 px.
- **Quote:** "A cage went in search of a bird." Upright, 15 px Plex Sans, `muted`, 16 above the field.
- **Wrong password:** no message; the box just clears.
- **Make it:** gtklock `-x` custom layout (.ui) for the label and entry, `-s` CSS for colours and size. Entry `invisible-char` 42 for `*`.

### 6.12 Wallpaper picker
- **Box:** a pop-up, 722 wide, centred. Five 128 × 72 tiles. Every tile carries a 1 px square frame at offset 3; only the chosen tile's frame shows, in green. Gaps between frames 4, so tiles sit 12 apart; outer padding 16 to the frames (20 to the tiles). The caption, the work's name, is centred below in `muted`.
- **Make it:** rofi, `listview { columns: 5; spacing: 4px; padding: 16px 16px 0 16px; }`, `element { padding: 3px; border: 1px; border-color: transparent; }`, `element selected.normal { border-color: @accent; }`. The chosen wallpaper is set with `swaybg`.

### 6.13 Terminals and apps (foot)
- **foot:** `font=Fira Mono:size=…` so cells are 20 px tall (verify), `pad=16x16 center`, `[colors] alpha=0.98`, palette from §2. All terminal text is 13, with no tracking and no second size.
- **herdr:**
  - sidebar 208 wide: SPACES / AGENTS in caps lines, items on whole cell rows, `herdr  ctrl a ?` on the last row;
  - panes split by 1 px `line` rules.
- **Neovim:** our colorscheme. `Normal` and `NormalNC` backgrounds `NONE`, so foot's alpha shows. The status line sits on the last cell row with no rule above it.
- **Claude Code:** an ANSI-only theme (no tinted diff backgrounds); the prompt box is 3 cell rows.
- **lazygit:**
  - panels 320 + 16 + 390 with 16 margins inside the 758 px window;
  - frames run through the middle of their cell row;
  - titles sit in the top border; text 12 from each frame;
  - selected panel frame `muted`.
- **rmpc:**
  - title row centred;
  - tab row with a rule through the next row;
  - sixel album art 200 × 200 (10 rows);
  - queue rows on the cell grid;
  - progress line on the last rows.
- **bluetui:** see §6.8.
- **fastfetch:** Void's ASCII logo, info in two columns with no divider.

### 6.14 Thunar and GTK apps
- **Window:** opaque ground.
- **Path bar:** 40 tall with a rule below.
- **Sidebar:** 208 wide, list padding 8, rows 32, caps headers 11, text inset 12.
- **Folder grid:** padding 16, 112 px tiles, 8 gaps.
- **Status bar:** 32, 13 `faint`.
- **Folder icons:** Papirus `folder-grey`, so green keeps its one meaning.
- **Make it:** a GTK3 theme CSS (our palette, 1 px borders, no shadows), `gtk-icon-theme-name=Papirus-Dark`, Papirus folder colour grey (links to `folder-grey`, built by `icons`).

### 6.15 GRUB
- **Menu:** a pop-up: 400 × 114, centred on the screen, square, 1 px `line-strong`. Rows 32, list padding 8, the chosen entry `accent`. Measured 19/19.
- **Logo:** Void Linux's official logo in Void greens (`rootfs/boot/grub/themes/void/logo.png`): 58 × 48, its box centred, 24 above the menu.
- **Key hint:** `enter start · ↑↓ choose` (no countdown: the menu shows only while a key is held), 11 mono `faint`, its cap top 24 below the menu.
- **Make it:** GRUB `theme.txt`: `+ boot_menu { left = 50%-200; top = 50%-57; width = 400; height = 114; item_height = 32; … }`, `+ image { file = "logo.png" … }`, `+ label` for the hint. Fonts converted with `grub-mkfont`.

### 6.16 Learning site
The site is a page in Firefox, built only from patterns the desktop already uses, so it reads as part of the system. All of §2–§5 applies: the palette, the 8 px grid, 1 px frames, square corners on everything, and green for "here, active or matching".

- **Header (like the bar):** a 33 px strip, square corners, 1 px `line-strong`, 16 from the window's top and sides, IBM Plex Mono 13/500.
  - Left, 24 in: `learn`. Right, 24 in: the date `Wed 16/12`.
  - Centre: the week as workspace marks. The days as letters M T W T F S S in 16 px slots, 18 apart: today `ink` between the green brackets; days with work `muted`; the rest `faint`.
- **Columns:** nav at 228, reading column 536–1383 (848, centred on 959.5), outline at 1460. Content starts 32 below the header.
- **Nav and outline (like rofi lists):** rows 32, text 17 `muted`, no boxes. The current lesson (nav) and the current section (outline) are green, weight 500. Group headings are small caps 11 `muted`, 24 above their first row.
- **Reading:** title 48 `ink`; lead 20/32 `muted`; body 20/36 `bwhite`, at most 680 wide; headings 24 `ink`, 48 above and 16 below.
- **Links:** `ink` with a 1 px `muted` underline 3 below the baseline; hovered or focused, the text and underline turn green.
- **Code (like a foot window):** ground with a 1 px `line` frame, padding 16, Fira Mono 17/30, coloured with the Neovim scheme's colours (§2 ANSI). A small-caps 11 label (`bash`, `python`) sits in the top frame line, 16 in, on a ground patch. Inline code is Fira Mono in `bwhite`, no box.
- **Exercises:** the question in body text; the answer hidden under a square button "show answer".
- **Buttons (like pop-ups):** square, 1 px `line-strong`, 52 tall, label 17 `muted`, centred. Hovered or focused: label and frame turn green. Pressed: no change in size or fill.
  - Review: "Had it" and "Missed it", 416 × 52 each, 16 apart, equal in weight; keys `1` and `2`.
- **Keyboard focus:** everywhere a 1 px green frame, offset 3, square. No glow.
- **Notices (like fnott):** a 320-wide square box, 16 from the top of the reading column, 1 px `line-strong`, padding 12 / 16, title 14/500, text 13 `muted`. Example: "back in 3 days".
- **Scrollbars:** 4 px `line-strong` thumb, no track, like GTK.
- **Make it:** static HTML and one CSS file built from these tokens; no web fonts beyond the packaged ones.

### 6.17 Typing
- **Prompt:** the text centred in the reading column, Fira Mono 24/40: typed letters `ink`, a typo red, the rest `faint`, the caret a 2 px green bar (the terminal's cursor, "here").
- **Stats:** three 240 columns split by 1 px `line` rules: speed, accuracy, time. Figures IBM Plex Mono 56/500 `ink`, labels small caps 11. Label centres at 718.5 / 959.5 / 1200.5.
- **Lessons:** chosen like the nav: the current stage green.

### 6.18 Chess
- **Board:** 8 × 104 = 832, x 544–1375, centred on 959.5. Light squares `surface`, dark squares `band`. Square, no frame shadow; a 1 px `line` frame.
- **Here:** the selected piece's square gets a 2 px green inset frame; its legal targets show 16 px `muted` squares (a 2 px square frame on captures).
- **Last move:** both squares framed 1 px `line-strong`, inset.
- **Panels:** puzzle list at 152 and side panel at 1440, each 64 from the board group, styled like the nav (rows 32, the current puzzle green). The move list in Fira Mono 17, the current move green.
- **Pieces:** Chessnut, recoloured (`assets/chess/`):
  - white: ink with ground lines;
  - black: ground with `muted` lines, using the white set's outline geometry.

## 7. Unverified: test these first in the build
1. Package names for IBM Plex Sans, Mono and Sans Arabic on Void.
2. Waybar (GTK3 CSS) renders the square frame and the 1 px optical text corrections like the mockup. GTK's text layout may need re-measuring.
3. Plex Mono 13 advance = 7.8 px in Pango.
4. foot with Fira Mono 13 gives 20 px rows; `line-height` may be needed. Also `pad … center` behaviour.
5. foot `alpha=0.98` with Neovim `Normal` background NONE; herdr panes use the default background.
6. fnott accepts RRGGBBAA in `background`.
7. eww shows a transparent window and the PNG pixel-exact.
8. gtklock `-x` places the label 16 above the entry, and the entry can be styled as a 200 × 40 box.
9. rofi: placeholder with the caret before it; centred entry text with the cursor after it; 18 px icons.
10. lazygit can match frame placement, titles and colours (its border styles are fixed sets).
11. Claude Code has an ANSI-only theme.
12. rmpc sixel art aligns to whole cell rows in foot.
13. bluetui's columns and wording as drawn.
14. The recording module: the update interval and the click target.
15. rofi image grid for the wallpaper picker; which wallpaper setter.
16. GRUB theme: exact `boot_menu` placement and `item_height`.

## 8. What can't be exact (measured limits)
- **A box with an odd number of spare pixels** splits them 1 px unevenly (marked "odd ±1" in the audit).
- **Text ink insets** include the font's side bearing (≤ 2 px).
- **Bar digits:** volume 0 and 100 sit ±1 from the rhythm (digit side bearings change with the value).
- **Odd-width icons** (speaker 19, muted 15) sit ±0.5 from their slot centre.
- **The lock-screen quote** centres at 959.0, because of its glyph shapes.
- **The typing prompt's ink** is within ±3 of the axis; its box is centred.
- **The Void logo** is asymmetric; its box is centred.
- **Terminal text** sits in cells: the font's cap and baseline offsets inside a 20 px row are fixed by foot. bluetui compensates with pad 15 / 19.
- **Window-derived widths** (758 inside the right column) are not multiples of 4; margins and gaps inside them are.

## 9. Files here
- `assets/`: Void's official logo (untouched) and the Chessnut pieces as used.
- The level icons live in `home/.local/share/levels/`, the GRUB logo in `rootfs/boot/grub/themes/void/`.
- `CREDITS.md`: sources and licences.
