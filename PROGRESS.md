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
- Done condition met on the final test ISO (0045570): a clean install boots by itself; `tools/vm-apptest.sh` 42 of 42; `tools/vm-shots.sh` 14 of 14; the learning site's keys (Enter, 1, t, Esc, c) work in the installed Firefox after the Esc fix (baa005d); `make check` passes.
- Name scans: the release ISO (label VOID_LIVE, host void-live) and the installed system hold no project or personal names.
- Release ISO (xz, no serial console) building from baa005d.

## Next
1. Copy the release ISO outside the repo with its SHA-256; merge design into main.
2. The owner's one confirmation list, then the clean-up.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
- The test VM has no GPU: after a test install, write `export WLR_RENDERER=pixman WLR_NO_HARDWARE_CURSORS=1` to the installed `/etc/profile.d/test-vm.sh` (with the serial login link). The shipped system has no VM code.
