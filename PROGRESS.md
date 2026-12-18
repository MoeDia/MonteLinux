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

## Now (19 Dec 2026)
- Final test ISO and release ISO built from 7e53092; the release ISO is 356 MB (lean live system,
  everything else downloaded fresh during the install), SHA-256 1a8efdfb…56d0, copied to
  ~/Downloads/void-20261218.iso with its .sha256 (checked OK).
- Name scan of the release ISO's live root and boot files: no project, outside or personal names
  (the one substring hit is "sensor" in Void's own /etc/services).
- Clean install from the final test ISO boots to the desktop by itself (chunk bar, green seconds and
  user name, EN); services: autologin tty1, spare tty2, no tty3-6.
- Running: app test, screen audit, file checks on that install.

## Next
1. Finish the checks above; merge design into main; push.
2. The owner's one confirmation list, then the clean-up.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
- The test VM has no GPU: after a test install, write `export WLR_RENDERER=pixman WLR_NO_HARDWARE_CURSORS=1` to the installed `/etc/profile.d/test-vm.sh` (with the serial login link). The shipped system has no VM code.
