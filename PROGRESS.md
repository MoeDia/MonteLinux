# Progress

**Done when:** `make check` exits 0:
- the ISO builds twice, byte for byte the same;
- it installs in the QEMU test VM;
- every app in `docs/decisions.md` starts and does its job (scripted checks);
- real VM screenshots pass every measurement in `docs/design/README.md`;
- shellcheck and the linters show 0 findings;
- the learning site has the full course, typing and chess, with 0 broken links;
- a scan of the ISO and the test install finds no project or outside name.

Then, on the real PC: `check-lights`, plus the GPU, 144 Hz and Steam checks.

## Milestones
| # | Milestone | Check | State |
|---|---|---|---|
| M0 | Tools: QEMU, the verified Void live ISO, a Void build VM | `xbps-query` works in the VM | done |
| M1 | Every program, its reason and its lesson (`docs/tools-and-lessons.md`) | no program without a lesson | done |
| M2 | Base install: ISO, installer, services, sound, auto-login into Sway | VM install boots to Sway, clean logs | in progress |
| M3 | Desktop: Sway, Waybar, rofi, fnott, gtklock, eww, foot, fonts, GTK, cursor, icons, wallpaper | screenshots pass the measurements | — |
| M4 | Apps: Firefox, Neovim, herdr, Claude Code, terminal tools, mpd/rmpc, Thunar, Transmission, LibreOffice, zathura, mpv/imv, screenshots and recording, cliphist, bluetui, Steam, ddcutil | a start-and-do test per app | — |
| M5 | Lights and cooler display (`src/lights`) | 48 unit tests; `check-lights` on the PC | code done |
| M6 | Learning site engine, typing, chess | browser tests | — |
| M7 | Course content | every tool covered, 0 errors | — |
| M8 | Wallpapers: 200 links, credits, downloader, 1080p cache | download and cache test | — |
| M9 | Reproducible ISO, full VM run, release | `make check` exits 0 | — |

## Now (18 Dec 2026)
- The test VM runs the installed system, synced to the branch with `tools/vm-sync.sh` (VM files still in `~/vm/monte`: pass `VM=~/vm/monte`).
- Screenshots of the real system: desktop, terminals, launcher, power, notices, Thunar, lock — published for the owner.
- Fixed from the screenshots: the level pop-up (eww replaces avizo), ع matched to EN (75 %, raised 3 px), brightness waiting state, launcher centring, lock field centred and 40 px, grey Public folder, bar death at login, workspace marks, clock, foot palette, notices, Thunar theme (GTK_THEME + dconf + xfconf), icons, lock field, launcher rows, user services (turnstile), real-time audio.

## Next
1. Neovim lazy-lock.json and a pinned lazy.nvim; udiskie mounting without polkit; the cursor theme; fastfetch logo colours.
2. Known limit: Thunar's sidebar headings come from its own list widget, which GTK CSS cannot style.
3. A fresh ISO from the current branch and a clean install, to prove the whole path again.
4. M4 app tests, then M6–M8.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
