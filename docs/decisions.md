# Decisions

What the system is and why, as it stands. The design's measurements are in `design/README.md`.

## Rules
1. **Zero layout defects.** No alignment, spacing, layout or border problem ships. Every real screen is measured against `design/README.md` by script and fixed without asking.
2. **Zero problems.** No warnings, errors, instability, build issues, unclean or slow code, or unreliable methods. It is a daily driver and must work 100 %.
3. **Clean and unrelated (owner, 19 Dec 2026).** The repo, the ISO and the PC relate to no outside project, person or entity: no other distribution, desktop or project, none of the owner's other work, no personal names, no sources or credits. Allowed: the programs the system runs, Void itself, and public names that are an intentional part of a lesson. Code is clean, structured, precise and fast, with plain names checked against Void's packages. The ISO and the PC are scanned by hand before release (`pc-checklist.md` § 14); no scan script exists, and its words are never written down here. At the very end the working files go (`CLAUDE.md`, `PROGRESS.md`, `docs/` and the test tools; the list confirmed with the owner then) and git history is flattened into one commit by a neutral author.
4. **Survives updates.** Every setting lives where xbps never overwrites it: our own files under /etc and /usr/local, configuration files xbps keeps on update, and the user's home. No package-owned file is replaced. A full `xbps-install -Su` in the test VM must leave the system clean.
5. **Stock apps only.** Upstream apps are never patched. Small scripts exist only for the features listed below.
6. **Every tool is intentional and taught.** Each installed program has a reason here and a lesson on the learning site.
7. **Nothing that checks ships** (owner, 19 Dec 2026: "0 checks involved"): no test or check program on the ISO or the PC. The real PC is checked by hand with [pc-checklist.md](pc-checklist.md); the repo's own test tools never reach the ISO.

## Hardware
- **PC:** AMD Ryzen, MSI board, Gigabyte RX 9060 XT (16 GB), wired network.
- **Monitor:** one LG, 1920 × 1080 at 144 Hz.
- **Keyboard:** Redragon K617, 61 keys, no Print or media keys.
- **Test machine:** an Apple M1 Mac (8 GB) running the ISO under QEMU; from 19 Dec 2026 the PC itself, where the final ISO is built.

## Base
- **Distro:** Void Linux, glibc. Packages from Void's official repositories only; no Flatpak. Exceptions, from their official releases: herdr and LocalSend (both pinned by checksum; LocalSend: owner, 19 Dec 2026) and Claude Code (its own installer).
- **Updates:** by hand, once a month, with `update`, then a restart (owner, 19 Dec 2026). It updates everything and leaves nothing behind: orphans, downloads and kernels older than the running one go, and the settings files this PC changes get no `.new-*` copies (`/etc/xbps.d/20-keep.conf`). The kernel that was running stays as a spare until a later update. No snapshots, no backups in the system.
- **Installer:** an ISO built with Void's `void-mklive`. It opens by itself from the USB: large letters, one centred question at a time (owner, 19 Dec 2026). It asks for a user name, a computer name (no suggestion), a password and the disk (no default; chosen with the arrows, then a last page that starts on "Go back"). It measures Void's mirrors, keeps the fastest for the PC, and downloads 16 packages at once. When the mirror falls to a fifth of its measured speed, it measures again and goes on from the fastest. UEFI only; the disk is wiped. Timezone Asia/Dubai. The ISO is minimal (owner, 18 Dec 2026): a live system that only runs the installer over a wired network, with no firmware but the wired Realtek files; every package, firmware included, is downloaded fresh during the install.
- **Login:** the PC starts locked (owner, 19 Dec 2026). tty1 logs in by itself, Sway locks at once, and the bar and everything else start behind the lock; if the screen cannot be locked, Sway closes. No disk encryption: the lock guards the desktop, not the disk.
- **Boot:** silent: no text and no cursor between the firmware's logo and the lock screen (owner, 19 Dec 2026); the kernel writes to screen 3. GRUB stays hidden unless a key is held, and when shown matches the palette.
- **Session:** seatd for the seat; turnstile for `XDG_RUNTIME_DIR` and Void's per-user runit services (`~/.config/service`): the session bus, PipeWire and mpd start at login, restart if they crash, and stop at logout. Sway starts straight from the login shell.
- **Real-time audio:** the user is in `_pipewire`, whose limits Void's PipeWire ships (rtprio 95); no RTKit.
- **Drivers:** AMD per Void's AMD page (firmware with CPU microcode, mesa, radeon Vulkan, `mesa-vaapi`); the 32-bit stack and Proton's open-file limit per the steam package's README.voidlinux. Codecs through ffmpeg.
- **Kernel (owner, 17 Dec 2026: "rock solid"):** held on the 6.18 long-term series (kernel.org LTS, projected end Dec 2028) as `linux6.18`; the `linux` meta package is ignored so an update never jumps series. 6.12 LTS is passed over because it likely predates the RX 9060 XT's driver (inference; unverified).
- **Performance (owner, 17 Dec 2026: "squeeze out maximum performance"):**
  - CPU mitigations off (`mitigations=off`), accepting the security cost;
  - the Ryzen's amd-pstate energy preference set to `performance` at boot (Void's `/etc/rc.local`);
  - a host-only initramfs (dracut), so boot loads only this PC's drivers, packed with lz4, which unpacks fastest;
  - the kernel's watchdog timers off (`nowatchdog nmi_watchdog=0`), for fewer interrupts (owner, 18 Dec 2026);
  - games: `split_lock_detect=off`, so the kernel does not slow games that do split locks, and `vm.max_map_count = 1048576` (`/etc/sysctl.d/10-games.conf`) (owner, 18 Dec 2026);
  - the SSD trimmed at every start, in the background (`/etc/runit/core-services/95-trim.sh`; owner, 18 Dec 2026);
  - full kernel preemption (`preempt=full`) for quicker response to input, audio and games, at about 1-2 % of heavy throughput (owner, 18 Dec 2026);
  - `/tmp` in memory (tmpfs), emptied at every restart (owner, 18 Dec 2026);
  - games: Mesa keeps up to 12 GB of compiled shaders (`MESA_SHADER_CACHE_MAX_SIZE=12G`, set at login), and file data is written out early in small amounts (`vm.dirty_bytes` 256 MB, `vm.dirty_background_bytes` 64 MB), so installs never stall the desktop (owner, 18 Dec 2026);
  - NTSYNC for Proton is built into Void's 6.18 kernel already; sched-ext would need the non-LTS 7.3 kernel and was declined (18 Dec 2026).
  - glibc, not musl: Steam and its 32-bit libraries exist only for glibc (checked against Void's repositories, 18 Dec 2026).
  - only the services that are needed run (runit); nothing else starts. Screen 1 is the desktop's autologin, screen 2 a spare console; Void's logins on screens 3-6 are removed (18 Dec 2026).
- **Logs:** Void's socklog (`socklog-unix`, `nanoklogd`), so problems can be read back in `/var/log/socklog/`.
- **Not used:** zram.
- **Secure Boot:** off on this PC (owner, 18 Dec 2026), so nothing is signed; GRUB and the kernel boot as Void ships them.
- **Files on the PC:** plain files. `rootfs/` is copied to `/`, `home/` into the user's home; the installer keeps nothing else.

## Desktop
- **Windows:** Sway, thin borders, 8 px gaps, no animation; nothing appears in two steps, flashes or jumps (owner, 19 Dec 2026). The screen's rate stands in Sway's config, so a reload keeps 144 Hz. Scrolling is smooth where the app can do it: Firefox and Neovim; the terminal, Thunar, Zathura and LibreOffice move by lines (owner, 19 Dec 2026). Workspaces 1–3 always shown; games open on 3.
- **Keyboard layouts:** US and Arabic, Alt+Shift.
- **Apps:**

| Job | App |
|---|---|
| Terminal | foot (no ligatures, no Arabic shaping) |
| Browser | Firefox, hardened by enterprise policy (`rootfs/etc/firefox/policies/policies.json`); extension updates on, Firefox's own updater off |
| Editor | Neovim, own small config |
| Bar | Waybar: three floating chunks along the top, framed like windows, 90 % black (owner, 18 Dec 2026) |
| Launcher | rofi + rofi-calc (Qalculate, currency included) |
| Notifications | fnott |
| Lock | gtklock, styled; swayidle only turns the monitor off while locked |
| Files | Thunar, with unpack and pack actions, and thumbnails (tumbler) |
| Sound | PipeWire with WirePlumber, the Pulse bridge and ALSA; wiremix |
| Steam | Void's package (multilib) |
| Video / pictures | mpv / imv |
| Music | mpd + rmpc |
| Screenshots / recording | grim + slurp + satty / wf-recorder |
| Clipboard | cliphist, in rofi with thumbnails |
| Network / Bluetooth | dhcpcd / bluetui |
| Torrents | rTorrent behind dtach, driven by the `torrent` script: magnet in, files picked, magnet out (owner, 19 Dec 2026); a link that names no tracker is given a public one, so its files show in seconds |
| Phone and PC files | LocalSend (owner, 19 Dec 2026) |
| Office | LibreOffice Writer, Calc and Impress only (owner, 19 Dec 2026) + zathura |
| Level pop-up | eww, showing pre-drawn pictures (18 Dec 2026) |
| Wallpaper | swaybg, picked in rofi |
| Brightness | ddcutil over DDC/CI, from user space |
| Terminal tools | fzf, zoxide, eza, bat, ripgrep, fd, delta, lazygit (`lg`), btop, pfetch (owner, 18 Dec 2026) |

- **Clock:** 12-hour with seconds; the date as a short weekday and dd/mm (`Wed 16/12 9:41:07 PM`).
- **Folders:** standard names. Screenshots go to `~/Pictures/Screenshots`, recordings to `~/Videos/Recordings`; both are also copied to the clipboard.
- **Idle:** the screen never locks or blanks on its own.
- **Not wanted:** night light, do-not-disturb, chat apps, weather, quick settings, a downloads tracker, notes, a theme switch.

## Features (small scripts)
- **Media:** one mpv window reused; music and any MPRIS player controlled from the keys; no sign in the bar (owner, 19 Dec 2026). A YouTube video left paused on a page you have gone away from stays paused.
- **mpv:** any format, GPU decoding with automatic CPU fallback, the high-quality profile, display-resample for 144 Hz, a 1 GiB / 512 MiB in-memory cache so seeks inside it skip the disk, resume where stopped.
- **Screen:** OCR of a region to the clipboard (tesseract, English and Arabic); a rofi picker for screen sharing.
- **Everyday:** a timer and stopwatch, opened by a click on the clock, with what is left shown beside it and a circle that empties; a calendar, opened by a click on the date, its month and year each centred between their arrows. The same click closes either (owner, 19 Dec 2026).
- **Files:** shrink or convert a picture or PDF (`shrink FILE`); USB drives mount by themselves (udiskie) and show by name in the bar; a click gives room left, Open and Eject (owner, 19 Dec 2026).
- **System:** a key-help sheet generated from the Sway config; a Bluetooth pop-up.
- **Lights and cooler display:** the MSI Mystic Light board, the Redragon K617, the card's logo and the cooler display (USB 1a2c:4184).
  - Monitor on: every light steady Void green `#478061`, sent to the LEDs as 12, 64, 10, which the owner picked by eye on the real lights (19 Dec 2026); the cooler display shows the CPU temperature.
  - Monitor off or asleep: all of it off at the same moment. No transitions, no cycling.
  - Locked: the monitor turns off after 8 s without a key or the mouse, every time; a key wakes it and the lights with it (owner, 19 Dec 2026). A wrong password is refused at once, and there is no limit on tries. The cooler display takes 3 s to go dark, so it is told 3 s early, and Sleep in the power menu waits 3 s.
- **Wallpapers (owner, 18 Dec 2026):** 94 dark, apocalyptic old-master works (public domain or CC0), cut to 1920 × 1080, kept in the repo (`home/Pictures/Wallpapers`, named after their titles, no metadata) and installed into `~/Pictures/Wallpapers`; the PC never downloads them. The picker keeps only thumbnails, and a deleted picture leaves nothing behind. The picker opens at the picture in use and shows its title and painter on top, from `~/.local/share/wallpapers.tsv`; it has no search (owner, 19 Dec 2026). Nothing names a source.

## Keys (Super, plus Sway's defaults)
- **Apps:** Super+D apps, Super+C calculator, Super+V clipboard, Super+/ key help.
- **Screen:** Super+S region (then satty), Super+Shift+S full screen, Super+R record (resize moves to Super+Shift+R).
- **Lock and power:** Super+Escape lock, Super+Shift+E power menu.
- **Sound:** Super+- / Super+= volume, Super+0 mute, Super+[ ] \ music.
- **Brightness:** Super+Shift+- / Super+Shift+= (they replace Sway's scratchpad key).
- **Focus:** the window under the pointer has the focus (owner, 18 Dec 2026).
- **Torrents:** Super+T the list, Super+Shift+T takes the copied magnet link (19 Dec 2026).
- **Bluetooth:** Super+Shift+B. **Sound mixer:** Super+M. The same key closes them, and so does Super+Shift+Q.
- **Wallpapers:** Super+Shift+W (owner, 18 Dec 2026).
- **Wallpapers and learning:** from the launcher.

## Look
- **Dark only, Void's colours.** From Void's handbook theme (`void-docs/src/theme/css/variables.css`) and Void's deep green `#295340`:
  - ground pitch black `#000000` (owner, 17 Dec 2026), text `#cccccc` (13.1 : 1), muted `#8f8f8f` (6.5 : 1), faint `#727272` (4.4 : 1);
  - accent, meaning "here": Void's dark-mode green `#62b086` (8.1 : 1);
  - Void's logo greens (`#478061`, `#295340`): only Void's logo and the PC's lights.
- **One accent means "here":** the focused window, the active workspace, the text cursor, and the chosen item in any list or menu. No exceptions: folders are grey (owner, 17 Dec 2026).
- **Red means live or wrong:** recording, critical notices (owner, 17 Dec 2026), typos, a failed command.
- **Shapes (owner, 18 Dec 2026):** square corners everywhere, nothing rounded: the bar, marks, the level pop-up, the lock field, menus, notices, windows, GTK apps, Firefox and the site. Pop-ups centred on the screen. No grey box behind a chosen item; its text turns accent green instead (owner, 17 Dec 2026).
- **Spacing:** an 8 px grid; windows 8 px apart and 8 px from the edges and from the bar, whose ends line up with the windows' frames. Everything opaque pitch black except the terminal, which is 90 % solid so the wallpaper shows through, dimmed (owner, 18 Dec 2026).
- **Fonts:** IBM Plex Sans for the interface, IBM Plex Mono for the bar, Fira Mono for terminals and notices, IBM Plex Sans Arabic for Arabic. Packaged fonts only. Smoothed for the monitor's red-green-blue stripes (`/etc/fonts/local.conf`; owner, 19 Dec 2026).
- **Cursor (owner, 19 Dec 2026):** Adwaita's black cursor at 16 px. Its smallest is 24, so the `pointer` script draws the smaller one from it, beside the icon theme.
- **Icons:** each app's own icon; folders and file types from Papirus, folders grey.
- **Lock screen:** the desktop's wallpaper as it is (owner, 19 Dec 2026), a square password field and nothing else (no quote: owner, 18 Dec 2026); a wrong password just clears the box.
- **Launcher:** an empty field, no words (owner, 18 Dec 2026).
- **The bar's three boxes** have the green frame of a window in use (owner, 19 Dec 2026). Every spot of a box answers a click.
- **A pop-up is the active window** while it is open (owner, 19 Dec 2026): its frame is green, the windows behind go grey, and Esc, the close key and the key or click that opened it close it (`front`). One at a time.
- **The timer's circle** is in the green of Void's logo: a filled shape in the accent looks lighter than its letters (owner, 19 Dec 2026).
- **The mouse in menus:** the row under it is the chosen one, and one click takes it (owner, 19 Dec 2026).
- **No lines inside menus, panels or app bars** (owner, 19 Dec 2026): space parts things; a line is only a frame.
- **Questions ("Save Document?"):** framed like a window, the question, then buttons 8 px apart, the default one green (owner, 19 Dec 2026).
- **Music:** rmpc in the desktop's look: no boxes, the title in the middle, one thin green line for the time (owner, 19 Dec 2026).
- **LibreOffice** opens on a page: no logo, no welcome; plain white icons. **LocalSend** is black and takes its green from the GTK theme.
- **Qt apps** (Syncplay) take the GTK colours and font (`QT_QPA_PLATFORMTHEME=gtk3`).

## Learning site
- **Form:** one offline static website, opened in Firefox from the launcher ("learn"), in the desktop's look. It is served on 127.0.0.1 only, started on first use, because Firefox runs Web Workers (the chess engine) only for http pages (18 Dec 2026).
- **Look (owner, 18 Dec 2026):** a terminal app in the browser: one monospace font and size, one column, a status line with only the days finished out of the course's days, and a key line; today opens the next lesson with Enter, so there is almost nothing to choose. Green marks only "here, active or matching".
- **Order:** Linux and the system, then programming, then typing, then chess.
- **Programming:** Python, Bash, Lua, git, Neovim, SQL, the web, Textual, C and Rust, plus an agents track and weekly projects.
- **Lessons:** read, then exercises with the answer hidden until revealed. Nothing grades the work.
- **One day at a time (owner, 18 Dec 2026):** the home page shows `day N / 233` and start; a day is the next lesson, five minutes of typing and one chess puzzle, each ended by finish; then "finished" until tomorrow. No choices, no ratings. Progress stays on this PC.
- **Scores:** none, except typing (speed, accuracy, time).
- **Typing:** lessons by stage.
- **Chess:** lessons and the daily puzzle, offline (no engine: 18 Dec 2026). The board and pieces are drawn in ASCII, your side in Void green (owner, 18 Dec 2026).
- **Programming tools** are installed from the start so every lesson works offline: gcc, make, gdb, valgrind, Rust, Python with uv, PostgreSQL (service off until a lesson starts it), Lua 5.4, tldr.

## Done for v1
- The ISO installs cleanly in the test VM.
- Every chosen app works.
- Every screen passes the layout measurements.
- The learning site holds the full course: lessons, typing and chess.

## How we work
- A work branch, merged to main at each milestone once its checks pass.
- Every option offered states what is given up.

The rules learned from corrections and incidents are in [lessons.md](lessons.md).
