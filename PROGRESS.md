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
| M1 | Every program, its reason and its lesson | no program without a lesson | done |
| M2 | Base install: ISO, installer, services, sound, auto-login into Sway | VM install boots to Sway, clean logs | done; final clean install pending |
| M3 | Desktop: Sway, Waybar, rofi, fnott, gtklock, eww, foot, fonts, GTK, cursor, icons, wallpaper | screenshots pass the measurements | — |
| M4 | Apps: Firefox, Neovim, herdr, Claude Code, terminal tools, mpd/rmpc, Thunar, Transmission, LibreOffice, zathura, mpv/imv, screenshots and recording, cliphist, bluetui, Steam, ddcutil | a start-and-do test per app | — |
| M5 | Lights and cooler display (`src/lights`) | 48 unit tests; `check-lights` on the PC | code done |
| M6 | Learning site engine, typing, chess | perft, engine answers over http | done |
| M7 | Course content | every tool covered, 0 errors | done (232 lessons) |
| M8 | Wallpapers: 200 links, credits, downloader, 1080p cache | download and cache test | — |
| M9 | Reproducible ISO, full VM run, release | `make check` exits 0 | — |

## Next: the final round on the PC (from 19 Dec 2026)
**Now:** the owner's list, `docs/pc-bugs.md`. Then the checklist, each check run by the session.
The owner installed the release ISO on the PC and found a few bugs. The work moves to the PC.
Done when: every box in `docs/pc-checklist.md` is ticked with proof, every reported bug is fixed
and proven on the PC, nothing that checks ships (checklist § 15), `make check` exits 0, and the
final ISO is built on the PC and scanned by hand. Start with `CLAUDE.md` § Start here; the first
step is the reminder to discuss updating (checklist § 13).
Not yet seen on a screen (19 Dec 2026, stopped when the owner moved to the PC): the wallpaper
picker with the paintings now stored in the repo under their titles, and an ISO built with them.
Check both on the PC first (checklist § 7, Wallpapers).

## Done (19 Dec 2026, hardening pass asked by the owner)
- Fixed and committed tonight (each proven on the test PC unless noted):
  home folders; Firefox welcome tab and restored blank tab; chess finish shown early; the day
  model (no skipping, splitting or doubling; reloads keep their place; Enter on answers);
  installer retries, clock, names, passwords, boot fallback, package cache (code + shell
  proofs; clean install pending); every shortcut on the Arabic layout; no held-key repeats;
  media keys; sleep locks; DDC probe once; wallpaper thumbnails per file name; clipboard
  thumbnails; OCR cut by letters; bar scripts restart; clock and layout widths fixed; a Sway
  reload keeps the wallpaper; keys list monospace and in words; chess panel wraps.
- Final run (19 Dec 2026): release ISO from 981324f, 356 MB, sha256 5bd7b1d3…2eba0e, in
  ~/Downloads/void-20261218.iso with its .sha256. Clean install: five home folders, empty
  package cache, Firefox first start shows one tab (the site). Synced 981324f: app test 42/42,
  screen audit 19/19, media play/pause/resume, brightness asked again after a minute. Name
  scan of the ISO and the install: only upstream words (inside "sensor", and a kernel keyboard driver's name).
- Seen in the VM only: with uBlock and Proton Pass the site shows about 30 s later than in a
  profile without them (uBlock holds pages until its lists load; emulated CPU). Check on the PC.

## Stress plan (each item: trigger on the test PC, screenshot or command output as proof)
1. Bar: workspaces 1-9 all open (left chunk grows evenly, order 1..9), back to 3; long media
   title (right chunk never reaches the clock); Arabic layout (width change, no jump of other
   chunks); recording indicator on.
2. Pop-ups: volume 0, 100, mute, past 100; brightness with no DDC monitor.
3. Wallpapers: a picture with spaces/quotes/non-ASCII name; a portrait picture; delete the
   current one (thumbnail and state cleaned, black, no error); picker with 95 pictures.
4. Lock: wrong password, then right; lock twice.
5. Launcher: open twice; keys list; power menu.
6. Learning site: reload mid-typing, back button, midnight, day 234, old progress data.
7. Install path: review findings; network drop; NVMe naming.
8. Then: app test, screen audit, name scan, release ISO, merge.

## Notes
- QEMU keeps its own Caps Lock/Shift state for VNC typing; a failed vncdo key name can leave
  it stuck (typed "TEST"). Reboot the test PC to reset; check /sys/class/leds/*capslock.
- Never send `!` to the serial shell (bash history expansion); write files through base64.
- vncdo key names: `super-=` (not equal), `bsp`, `esc`, `caplk`; the `\s` sed class needs GNU sed.
- In this tool shell `ls` is an alias that can hang; use `/bin/ls`.
- vncdo types `:` only as `key shift-;`; it mangles `|` and `$`.
- The test VM has no GPU: after a test install, write `export WLR_RENDERER=pixman WLR_NO_HARDWARE_CURSORS=1` to the installed `/etc/profile.d/test-vm.sh` (with the serial login link). The shipped system has no VM code.
