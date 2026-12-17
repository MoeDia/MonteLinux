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
| M3 | Desktop: Sway, Waybar, rofi, fnott, gtklock, avizo, foot, fonts, GTK, cursor, icons, wallpaper | screenshots pass the measurements | — |
| M4 | Apps: Firefox, Neovim, herdr, Claude Code, terminal tools, mpd/rmpc, Thunar, Transmission, LibreOffice, zathura, mpv/imv, screenshots and recording, cliphist, bluetui, Steam, ddcutil | a start-and-do test per app | — |
| M5 | Lights and cooler display (`src/lights`) | 48 unit tests; `check-lights` on the PC | code done |
| M6 | Learning site engine, typing, chess | browser tests | — |
| M7 | Course content | every tool covered, 0 errors | — |
| M8 | Wallpapers: 200 links, credits, downloader, 1080p cache | download and cache test | — |
| M9 | Reproducible ISO, full VM run, release | `make check` exits 0 | — |

## Now
- A TEST=1 ISO is building in the build VM (`/root/void.iso`, log `/root/iso-build.log`). It predates the newest commits: after installing, copy the latest `home/` and `rootfs/` into the VM.
- Test VMs live in `~/vm/monte` until both VMs are stopped; then move it to `~/vm/void` (the tools' default) or pass `VM=`.
- The test VM is driven over its serial console (`tools/vmctl.py ~/vm/…/test.sock`); VNC is for screenshots.

## Next
1. Install from the new ISO; log check; scan the installed disk for names.
2. Screenshots; measure against `docs/design/README.md` (write `tools/audit-shots.py`); fix.
3. Open items: Neovim `lazy-lock.json` and a pinned lazy.nvim; udiskie mounting without polkit; the cursor theme.
4. M4, then M6–M8.

## Notes
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
