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
| M2 | Base install: ISO, installer, services, sound, auto-login into Sway | VM install boots to Sway, clean logs | done; final clean install pending |
| M3 | Desktop: Sway, Waybar, rofi, fnott, gtklock, eww, foot, fonts, GTK, cursor, icons, wallpaper | screenshots pass the measurements | — |
| M4 | Apps: Firefox, Neovim, herdr, Claude Code, terminal tools, mpd/rmpc, Thunar, Transmission, LibreOffice, zathura, mpv/imv, screenshots and recording, cliphist, bluetui, Steam, ddcutil | a start-and-do test per app | — |
| M5 | Lights and cooler display (`src/lights`) | 48 unit tests; `check-lights` on the PC | code done |
| M6 | Learning site engine, typing, chess | perft, engine answers over http | done |
| M7 | Course content | every tool covered, 0 errors | done (232 lessons) |
| M8 | Wallpapers: 200 links, credits, downloader, 1080p cache | download and cache test | — |
| M9 | Reproducible ISO, full VM run, release | `make check` exits 0 | — |

## Now (18 Dec 2026)
- M3 design: `tools/vm-shots.sh` + `tools/audit-shots.py` pass 14 of 14 on the test VM (bar, workspaces, ain/EN, launcher, power, level pop-up, lock).
- M6 site engine and M7 content done: 232 lessons build; `make check` passes (shellcheck, Python, chess perft, site up to date).
- M8: wallpaper list being researched; the picker fetches Wikimedia's 1920 px copies.
- A TEST=1 ISO is building from ec33974 for the clean reinstall.

## Next
1. Clean install from the new ISO; `tools/vm-apptest.sh`; `tools/vm-shots.sh`; verify the facts the lesson writers flagged (svlogtail, vkpurge, xbps .new files, postgresql service and socket, Transmission port).
2. Wallpaper list in; fetch test.
3. Neovim lazy-lock.json and pinned lazy.nvim; the cursor theme; fastfetch logo colours.
4. Release ISO (xz), final review, merge to main.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
