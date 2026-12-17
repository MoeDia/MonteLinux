# Tools and lessons (17 Dec 2026)

Every program in MonteLinux, why it is there, and the lesson that teaches it (rule: decisions.md "Learning site").
"adapt" = an FK lesson in `~/repos/FK1.0/docs/lessons/` to rewrite for Void + Sway + runit. Matching to FK lessons was done from titles and a keyword search, not full reads.
Sections cited: **Base**, **Desktop**, **Own** (Our own features), **Keys**, **Look**, **Learn** (Learning site), **R5–R12** (Design rounds), **HW** (Hardware).

## Inventory

| Program | Why it's here | Lesson | Part |
|---|---|---|---|
| Void Linux (glibc) | the distro, fast and stable (Base) | NEW: What Void is, and where things live | system |
| runit | Void's service manager; the start-up stays plain (Base, Learn) | NEW: Services with runit (sv, /var/service) | system |
| xbps | the package manager; updates by hand only (Base) | `updates.md` adapt | system |
| void-mklive installer | our own ISO: name, password and disk only (Base) | NEW: How this system was installed | system |
| GRUB | hidden boot menu in our colours (Base) | NEW: The boot, from GRUB to the desktop | system |
| Sway | the window manager (Desktop) | `tiling-windows.md` adapt; `workspaces.md` adapt | system |
| Waybar | the bar: workspaces, clock, music, sound, layout, calendar (Desktop, Own, R5) | `the-bar.md` adapt | system |
| rofi + rofi-calc | launcher and calculator (Desktop, Keys) | `launcher.md` adapt; `calculator-downloads.md` adapt (calculator only) | system |
| rofi scripts: power menu, key-help, timer, wallpaper picker, screen-share picker | our small features (Own, Keys, R5) | `menus.md` + `menus-all-together.md` adapt; `power-and-session.md` adapt | system |
| fnott | notifications (Desktop) | `when-a-notice-asks.md` adapt | system |
| gtklock | styled lock screen (Desktop, Own) | `lock-screen.md` adapt | system |
| swayidle | idle handling (Desktop) | `lock-screen.md` adapt (same lesson) | system |
| avizo | volume and brightness pop-up (Desktop, R12) | NEW: Volume and brightness, keys and pop-up | system |
| foot | the terminal (Desktop) | `terminal-first-steps.md` adapt | system |
| Bash (shell) | the shell everything is typed in (Learn) | `how-a-command-runs.md`, `six-keys.md`, `bash-moves.md`, `tab-history-ctrl-r.md`, `copy-move-remove.md`, `files-and-paths.md`, `home-folders.md` adapt; `bash-*.md` (9) adapt | system / programming |
| man + tldr | help pages | `help-man-tldr.md` adapt | system |
| Firefox (hardened, dune-style) | the browser (Desktop, Non-negotiable 5) | `firefox-keys.md`, `firefox-search-tabs.md`, `firefox-reading-mode.md`, `firefox-extensions-privacy.md` adapt | system |
| Neovim (~10 plugins) | the editor (Desktop) | `nvim-never-stuck.md`, `nvim-moves.md`, `nvim-daily-keys.md`, `nvim-use-cases.md`, `nvim-his-config.md` adapt | programming |
| herdr | room for several agents (HW) | `agents-herdr.md` adapt | programming |
| Claude Code | official installer (Desktop) | `agents-*.md` (12) adapt | programming |
| git | version control (Learn) | `git-*.md` (6) adapt | programming |
| lazygit (`lg`) | dune tool, kept (Learn) | NEW: lazygit, git in one screen | programming |
| delta | dune tool: readable diffs (Learn) | NEW: delta, diffs you can read (or fold into the lazygit lesson) | programming |
| fzf, fd, ripgrep | dune tools (Learn) | `fzf-fd-ripgrep.md` adapt | system |
| zoxide, eza, bat | dune tools (Learn) | `zoxide-eza-bat.md` adapt | system |
| btop | dune tool (Learn) | NEW: btop, what the PC is doing | system |
| fastfetch | dune tool; full Void logo in our colours (Learn, HW) | NEW: fastfetch, the system at a glance (could merge with btop) | system |
| mpd + rmpc | music, shown in Waybar (Desktop, R5) | NEW: Music with mpd and rmpc | system |
| mpv | video; new videos open in the running mpv (Desktop, Own) | `syncplay-and-mpv.md` adapt | system |
| Syncplay 1.7.6 | watch together (Own) | `syncplay-and-mpv.md` adapt (same lesson) | system |
| imv | pictures (Desktop) | NEW: Opening files: Thunar, imv, zathura, LibreOffice | system |
| Thunar (+ archive custom actions) | files (Desktop, Own) | NEW: same "Opening files" lesson; `yazi.md` replaced | system |
| zathura | PDFs (Desktop) | NEW: same "Opening files" lesson | system |
| LibreOffice | office (Desktop) | NEW: same "Opening files" lesson | system |
| Transmission (GTK) | torrents (Desktop) | NEW: Torrents with Transmission | system |
| grim + slurp + satty | screenshots (Desktop, Keys) | `screenshots-recordings.md` adapt | system |
| wf-recorder | recording, red dot in bar (Desktop, R10) | `screenshots-recordings.md` adapt | system |
| tesseract (eng + ara) | OCR of a region to clipboard (Own) | `screenshots-recordings.md` adapt (add OCR section) | system |
| cliphist (+ cliphist-rofi-img) | clipboard history (Desktop) | `clipboard.md` adapt | system |
| shrink/convert script | copied picture or PDF (Own) | `clipboard.md` adapt (add section) | system |
| PipeWire + wiremix | sound (Desktop) | NEW: Sound with PipeWire and wiremix | system |
| bluetui | Bluetooth, Super+Shift+B pop-up (Desktop, R5) | NEW: Bluetooth with bluetui | system |
| dhcpcd | wired network only (Desktop) | NEW: The network, one cable and dhcpcd | system |
| udiskie | drives menu: notice, open, eject (Own) | NEW: USB drives, plug to eject | system |
| ddcutil | real monitor brightness (Own) | NEW: same lesson as avizo | system |
| lights/cooler service | lights follow the monitor (Own) | `lights-and-cooler.md` adapt | system |
| Steam (multilib) | games on workspace 3 (Desktop) | `steam-games.md` adapt | system |
| GNU Stow | dotfiles linked into the repo (Desktop) | NEW: Your settings are a folder (Stow) | system |
| Papirus, cursor theme, fonts, GTK/Qt theme | the look (Look, R12) | `theme-and-wallpapers.md` adapt (look only) | system |
| Wallpaper picker + setter | 200 wallpapers, rofi picker (HW, R5) | `theme-and-wallpapers.md` adapt | system |
| Python, pytest, Textual | programming course (Learn) | lessons on variables, lists, files, tests, Textual etc. (~45) adapt | programming |
| Lua | programming course (Learn) | `lua-*.md` (12) adapt | programming |
| PostgreSQL + psycopg | SQL track (Learn) | `sql-*.md` (13) adapt | programming |
| HTML/CSS/JS, htmx, FastAPI | web track (Learn) | `html-*`, `css-*`, `js-*`, `htmx-*`, `http-basics`, `web-*` adapt | programming |
| gcc, make, gdb, valgrind | C track (Learn) | `c-*.md` (11 of 13) adapt | programming |
| Rust (cargo), ratatui | Rust track (Learn) | `rust-*.md` (5), `ratatui-first-app.md` adapt | programming |
| Learning site (offline, in Firefox) | "learn" from rofi (Learn) | NEW: How to use this course | system |
| Typing trainer | lessons by stage, speed shown (Learn, R12) | NEW: typing lessons by stage (none in FK) | typing |
| Stockfish (WASM) + Chessnut pieces | chess offline (Learn, R5) | NEW: chess lessons, puzzles, games (none in FK) | chess |

## 1. FK lessons that teach what is gone

| FK lesson | Teaches | Verdict |
|---|---|---|
| `snapshots.md`, `snapshots-in-practice.md` | snapper/btrfs snapshots | drop (Base: no snapshots) |
| `backups.md` | snapshots vs backups, kawa tools | drop (Desktop: no backups) |
| `yazi.md` | yazi | drop (Thunar replaces it) |
| `c-dwl-config.md`, `c-dwl-patch.md` | dwl C config and patches | rewrite: C on a non-system example (no patches rule) |
| `notices-dnd.md` | mako + do-not-disturb | drop (DND not wanted); fnott goes in `when-a-notice-asks.md` |
| `local-model.md` | ollama | drop (not chosen) |
| `books-and-notes.md` | notes, kawa tools | drop (notes not wanted) |
| `inventory-menu.md` | app inventory menu | drop (not wanted; this file replaces it) |
| `health-report.md`, `repair-and-verify.md` | FK's kawa health/repair tools | drop |
| `keeping-it-healthy.md` | dnf/systemctl routine | rewrite for Void (xbps + sv) |
| `updates.md` | dnf updates | rewrite for Void (xbps-install -Su) |
| `system-review.md` | FK system recap | rewrite for Void |
| `calculator-downloads.md` | calculator + downloads tracker | rewrite: rofi-calc only |
| `menus.md`, `menus-all-together.md` | panels, quick settings, kawa menus | rewrite for rofi menus |
| `theme-and-wallpapers.md` | night/day theme switch | rewrite: dark only + wallpaper picker |
| `when-a-notice-asks.md` | mako, systemctl | rewrite for fnott |
| `launcher.md`, `clipboard.md`, `lock-screen.md`, `lights-and-cooler.md`, `steam-games.md` | kawa-* tools, dnf/flatpak | rewrite for Void (in table) |
| `doors-and-security-1.md` | kawa, ollama | rewrite (open ports on Void, no ollama) |
| `harmony-services.md`, `harmony-stack-map.md`, `harmony-which-language.md`, `harmony-memory.md` | systemd, dwl, dnf | rewrite for runit + Sway |
| `c-make.md`, `c-compile-link.md`, `c-structs.md`, `c-pointers.md`, `c-strings.md`, `c-gdb.md` | dwl examples | rewrite: drop dwl examples |
| `ratatui-first-app.md` | mentions yazi | light edit |

## 2. Programs with no lesson yet: 19 NEW lessons
1. What Void is, and where things live
2. Services with runit
3. How this system was installed
4. The boot, from GRUB to the desktop
5. Volume and brightness (avizo, ddcutil)
6. lazygit, git in one screen
7. delta, diffs you can read
8. btop, what the PC is doing
9. fastfetch, the system at a glance
10. Music with mpd and rmpc
11. Opening files: Thunar, imv, zathura, LibreOffice
12. Torrents with Transmission
13. Sound with PipeWire and wiremix
14. Bluetooth with bluetui
15. The network, one cable and dhcpcd
16. USB drives, plug to eject (udiskie)
17. Your settings are a folder (Stow)
18. How to use this course
19. Typing and chess: whole new course parts (counted as 1 each: typing track, chess track)

## 3. Questions (unintentional or unexplained in decisions.md)
1. **Hidden dependencies not listed:** Sway on Void needs a seat manager (elogind or seatd) and dbus; screen sharing needs xdg-desktop-portal-wlr; a wallpaper setter (design README §6.12 says swaybg, "verify"); rsvg-convert (librsvg-utils, R8); Qalculate (rofi-calc). Each needs a reason line and a lesson mention?
2. **Music keys:** Super+[ ] \ control music and Waybar's mpris module, but no playerctl or mpc is listed. Which does the work?
3. **swayidle vs "never locks or blanks on its own":** what does swayidle do then? Only the 5 s monitor-off after locking?
4. **Sleep ("everything off")**: no sleep tool or key is named (elogind? zzz?).
5. **Stale text:** R5 says "Both wob levels" but avizo replaced wob; Look says Inter, but R12 replaced it with IBM Plex Sans; Look says IBM Plex Mono for code, R12 says Fira Mono for the terminal.
6. **Programming tools not in Desktop list:** PostgreSQL, gcc/make/gdb/valgrind, Rust, Python packages (Textual, FastAPI, psycopg, pytest), tldr. Installed by default, or by the lessons when needed?
7. **Night light** appears twice ("none" and "not wanted"): fine, but is any colour-temperature tool to be absent for sure?
8. **Screen-share picker** uses "stock portal" while Stoat calls are in Firefox without sound sharing: is screen sharing still wanted?

## Counts
- Programs (table rows): 58
- FK lessons to adapt: about 170 (all of programming and agents, plus ~30 system lessons)
- NEW lessons: 19 (17 system + typing track + chess track)
- FK lessons to drop: 10 (`snapshots`, `snapshots-in-practice`, `backups`, `yazi`, `notices-dnd`, `local-model`, `books-and-notes`, `inventory-menu`, `health-report`, `repair-and-verify`; the 2 dwl lessons are rewritten, not dropped)
