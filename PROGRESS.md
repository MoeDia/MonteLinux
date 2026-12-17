# ma: progress

**Done when:** `make check` exits 0. That means:
- the ISO builds twice, byte for byte the same;
- it installs in the QEMU VM, asking only for name, password and disk;
- every app in docs/decisions.md starts and does its job (scripted checks);
- the layout audit of real VM screenshots against docs/design/ has 0 FAIL;
- shellcheck and the linters show 0 warnings;
- the learning site has the full course, typing and chess, with 0 broken links.

After that, the owner runs `system-check` on the real PC (GPU, 144 Hz, RGB, cooler, Steam).

Rules: docs/decisions.md (non-negotiables at the top). The design is in docs/design/README.md. Work on branch `build/<milestone>`; merge to main when a milestone's checks pass.

## Milestones
| # | Milestone | Check | State |
|---|---|---|---|
| M0 | Tools: QEMU on the Mac, the official Void x86_64 glibc live ISO (checksum and signature checked), a Void build VM for void-mklive, FK1.0 re-cloned read-only | VM boots; `xbps-query` works inside it | done 17 Dec |
| M1 | Tools and lessons inventory: every program, its reason, its lesson; gaps closed in decisions.md | table complete, no program without a lesson | done 17 Dec (docs/tools-and-lessons.md; 19 new lessons) |
| M2 | Base install: ISO (void-mklive), installer (name, password, disk; no default disk), Void base, runit services, dhcpcd, PipeWire, auto-login into Sway | VM install from ISO boots to Sway with no errors in the logs | next |
| M3 | Desktop: Sway, Waybar, rofi + modes, fnott, gtklock, swayidle, avizo pictures, foot, fonts, GTK/Qt theme, cursor, icons, wallpaper picker | screenshot audit 0 FAIL against docs/design | — |
| M4 | Apps and tools: Firefox (policies), Neovim, herdr, Claude Code, terminal tools, rmpc/mpd, Thunar, Transmission, LibreOffice, zathura, mpv/imv, satty/grim/slurp/wf-recorder, cliphist, bluetui, Steam, Syncplay, ddcutil | scripted start-and-do test per app | — |
| M5 | Lights and cooler: the cleaned-up kawa-rgb as a runit service, following the monitor | unit tests + the `system-check` hardware test | code done 17 Dec: 0 warnings, 48 tests pass; hardware proof waits for the PC (`check-lights`) |
| M6 | Learning site: engine (days, review, progress), typing, chess (Stockfish WASM, Chessnut) | browser tests, audit 0 FAIL | — |
| M7 | Course content: the system part written fresh for Void; FK's programming, agents, projects and Harmony lessons cleaned; a lesson for every tool | lesson checker 0 errors, every tool covered | — |
| M8 | Wallpapers: 200 links with credits, the downloader, 1080p cache | download + cache test | — |
| M9 | Final: reproducible ISO, full VM run, `system-check`, docs, release | `make check` exits 0 | — |

## Log
- 2026-12-17: design approved and committed (`design` branch, 0d6ed98). Build starts at M0.
- 2026-12-17: M0 done.
  - The Void live ISO 20250202's checksum and signature were verified with Void's minisign key.
  - The build host is installed on ~/vm/ma/build.qcow2, started by tools/vm-build-host.sh, root password `build`, and driven by tools/vmctl.py.
- 2026-12-17: M1 done: docs/tools-and-lessons.md. The gap defaults are recorded in decisions.md.
- 2026-12-17 M2/M3 in progress:
  - **Done:** package list (all names verified in Void), installer (iso/installer), system/setup.sh, the autologin service, the ISO build (void-mklive pinned at 92e580a, after the v20250202 tag failed on kernel 6.18), Sway, Waybar (+ the level pictures renderer), the rofi themes, fnott, foot, the gtklock layout, GTK, and the icon theme (icons).
  - **Still to do in M2/M3:**
    - GRUB theme (logo, menu 400×114) and hidden menu in /etc/default/grub;
    - recoloured cursor theme "Void-cursor";
    - wallpaper (rofi picker + swaybg + restore + 1080p cache);
    - sudoers rule for zzz/reboot/poweroff without a password (the power menu uses `sudo -n`);
    - lights (M5) is called by power;
    - screen-share picker (xdg-desktop-portal-wlr chooser);
    - OCR, timer, shrink/convert, Thunar archive actions, drives (udiskie), key-help sheet;
    - then: build the ISO → install in the UEFI test VM → screenshots → layout audit.
  - **Note:** in this tool shell, `ls` (aliased to eza) can hang; use /bin/ls.
- 2026-12-17 (later):
  - **Written and linted (0 shellcheck findings):**
    - GRUB theme; power sudo rule; wallpaper picker + cache (tested on the Mac);
    - bash + terminal tools; Firefox policy; Neovim + colour scheme;
    - fastfetch; delta; lazygit; btop; mpd + rmpc;
    - OCR, timer, shrink, keys, launcher entries; Thunar actions; screen-share portal; herdr (pinned sha256) + Claude Code;
    - display mode picked at session start.
  - **ISO:** TEST=1 builds use lzo/lz4 (xz takes hours under emulation) and add a serial root console for tools/vmctl.py.
  - **M5:** the lights work is with a subagent (src/lights).
- 2026-12-17 (evening):
  - **Owner rules added (decisions.md 3a):** nothing on the PC or ISO names this work; plain files, no Stow, no repo copy; repo renamed to `ma`. Layout is now rootfs/ (to /), home/ (to ~), src/, install/; the ISO carries only those.
  - **First VM install found and fixed:** no DHCP on the live image, loop devices offered as disks, silent installer, Void's skel dotfiles blocking the home files, missing 32-bit Steam stack, missing turnstile / PipeWire links / i2c access / portal environment.
  - **Review fixes done:** level, layout, media, record, lock, session, clipboard rewritten (event-driven, flock, honest errors); build.sh hardened.
  - **VM dirs:** the scripts now default to ~/vm/void; the files still live in ~/vm/monte until the VMs are stopped and the folder is moved.
  - **Next:**
    1. TEST=1 ISO from d2ad5be (building) → `tools/vm-test.sh new` → install (drive over the serial console with tools/vmctl.py on test.sock);
    2. copy the latest home/ and rootfs/ into the VM; log check; banned-word scan of the installed disk (Mac side only);
    3. screenshots; audit against docs/design (tools/audit-shots.py); fix;
    4. still open from review: nvim lazy-lock.json, udiskie mounting without polkit, cursor theme; then M4, M6–M8.
  - **Open, for the owner's report:**
    - Firefox: extension updates kept on, Firefox's own updater off;
    - GRUB hint without "5 s" (no countdown when the menu is opened by a key);
    - clangd package name (clang-tools-extra) to check.
