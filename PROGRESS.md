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
- A clean install from the ISO of 680e806 stopped at the boot loader: the kernel hold also skipped dracut and the firmware. Fixed (linux-base); also OCR languages, qt6-wayland, the session stopping before Firefox's style. On the repaired test PC: `tools/vm-apptest.sh` 41 of 41, `tools/vm-shots.sh` 14 of 14.
- Owner's design changes done and audited: square corners, top-line bar, no words in the launcher or on the lock screen, pfetch, line caret, site header shows days finished only.
- Lesson facts checked on the installed system: postgresql18 paths, svlogtail, vkpurge, socklog folders, xbps .new-<version>, Transmission 51413. `xbps-install -Syu` runs clean with the kernel held.
- A TEST=1 ISO is building from 4dafe7a.

## Next
1. Fresh install from that ISO; it must boot without help; app test and screen audit again.
2. Release ISO (xz), banned-word scan of ISO and install, copy outside the repo with its checksum, merge to main.
3. One confirmation list to the owner, then the clean-up.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
