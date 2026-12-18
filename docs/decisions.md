# Decisions

What the system is and why, as it stands. The design's measurements are in `design/README.md`.

## Rules
1. **Zero layout defects.** No alignment, spacing, layout or border problem ships. Every real screen is measured against `design/README.md` by script and fixed without asking.
2. **Zero problems.** No warnings, errors, instability, build issues, unclean or slow code, or unreliable methods. It is a daily driver and must work 100 %.
3. **Clean and unbranded.** The installed PC and the ISO read as if Void built them: no project name or outside name anywhere, no notes, no history; only what runs is installed. Code is clean, structured, precise and fast, with plain names checked against Void's packages. Before release the ISO and a test install are scanned from the Mac; no scan script exists in the repo or on the PC.
4. **Survives updates.** Every setting lives where xbps never overwrites it: our own files under /etc and /usr/local, configuration files xbps keeps on update, and the user's home. No package-owned file is replaced. A full `xbps-install -Su` in the test VM must leave the system clean.
5. **Stock apps only.** Upstream apps are never patched. Small scripts exist only for the features listed below.
6. **Every tool is intentional and taught.** Each installed program has a reason here and a lesson on the learning site.
7. **Real-PC parts** (GPU, 144 Hz, lights, cooler, Steam) come with a one-command test to run on the PC.

## Hardware
- **PC:** AMD Ryzen, MSI board, Gigabyte RX 9060 XT (16 GB), wired network.
- **Monitor:** one LG, 1920 × 1080 at 144 Hz.
- **Keyboard:** Redragon K617, 61 keys, no Print or media keys.
- **Test machine:** an Apple M1 Mac (8 GB) running the ISO under QEMU.

## Base
- **Distro:** Void Linux, glibc. Packages from Void's official repositories only; no Flatpak. Exceptions, from their official releases: herdr (pinned by checksum) and Claude Code (its own installer).
- **Updates:** by hand (`xbps-install -Su`). No snapshots, no backups in the system.
- **Installer:** an ISO built with Void's `void-mklive`. It asks for a user name, a computer name (no suggestion), a password and the disk (no default; typed twice). UEFI only; the disk is wiped. Timezone Asia/Dubai. The ISO is minimal (owner, 18 Dec 2026): a live system that only runs the installer over a wired network, with no firmware but the wired Realtek files; every package, firmware included, is downloaded fresh during the install.
- **Login:** auto-login on tty1, no disk encryption.
- **Boot:** quiet. GRUB stays hidden unless a key is held, and when shown matches the palette.
- **Session:** seatd for the seat; turnstile for `XDG_RUNTIME_DIR` and Void's per-user runit services (`~/.config/service`): the session bus, PipeWire and mpd start at login, restart if they crash, and stop at logout. Sway starts straight from the login shell.
- **Real-time audio:** the user is in `_pipewire`, whose limits Void's PipeWire ships (rtprio 95); no RTKit.
- **Drivers:** AMD per Void's AMD page (firmware with CPU microcode, mesa, radeon Vulkan, `mesa-vaapi`); the 32-bit stack and Proton's open-file limit per the steam package's README.voidlinux. Codecs through ffmpeg.
- **Kernel (owner, 17 Dec 2026: "rock solid"):** held on the 6.18 long-term series (kernel.org LTS, projected end Dec 2028) as `linux6.18`; the `linux` meta package is ignored so an update never jumps series. 6.12 LTS is passed over because it likely predates the RX 9060 XT's driver (inference; unverified).
- **Performance (owner, 17 Dec 2026: "squeeze out maximum performance"):**
  - CPU mitigations off (`mitigations=off`), accepting the security cost;
  - the Ryzen's amd-pstate energy preference set to `performance` at boot (Void's `/etc/rc.local`);
  - a host-only initramfs (dracut), so boot loads only this PC's drivers, packed with lz4, which unpacks fastest;
  - the kernel's watchdog timers off (`nowatchdog nmi_watchdog=0`), for fewer interrupts (owner, 18 Dec 2026);
  - games: `split_lock_detect=off`, so the kernel does not slow games that do split locks, and `vm.max_map_count = 1048576` (`/etc/sysctl.d/10-games.conf`), as Fedora, Arch and SteamOS set (owner, 18 Dec 2026);
  - the SSD trimmed at every start, in the background (`/etc/runit/core-services/95-trim.sh`; owner, 18 Dec 2026);
  - full kernel preemption (`preempt=full`) for quicker response to input, audio and games, at about 1-2 % of heavy throughput (owner, 18 Dec 2026);
  - `/tmp` in memory (tmpfs), emptied at every restart (owner, 18 Dec 2026);
  - games: Mesa keeps up to 12 GB of compiled shaders (`MESA_SHADER_CACHE_MAX_SIZE=12G`, set at login), and file data is written out early in small amounts (`vm.dirty_bytes` 256 MB, `vm.dirty_background_bytes` 64 MB, Omarchy's values), so installs never stall the desktop (owner, 18 Dec 2026; [research](research/cachyos-omarchy-performance.md));
  - NTSYNC for Proton is built into Void's 6.18 kernel already; sched-ext would need the non-LTS 7.3 kernel and was declined (18 Dec 2026).
  - glibc, not musl: Steam and its 32-bit libraries exist only for glibc (checked against Void's repositories, 18 Dec 2026).
  - only the services that are needed run (runit); nothing else starts. Screen 1 is the desktop's autologin, screen 2 a spare console; Void's logins on screens 3-6 are removed (18 Dec 2026).
- **Logs:** Void's socklog (`socklog-unix`, `nanoklogd`), so problems can be read back in `/var/log/socklog/`.
- **Not used:** zram, gamemode.
- **Secure Boot:** off on this PC (owner, 18 Dec 2026), so nothing is signed; GRUB and the kernel boot as Void ships them.
- **Files on the PC:** plain files. `rootfs/` is copied to `/`, `home/` into the user's home; the installer keeps nothing else.

## Desktop
- **Windows:** Sway, thin borders, 8 px gaps, no animation. Workspaces 1–3 always shown; games open on 3.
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
| Files | Thunar, with unpack and pack actions |
| Sound | PipeWire with WirePlumber, the Pulse bridge and ALSA; wiremix |
| Steam | Void's package (multilib) |
| Video / pictures | mpv / imv |
| Music | mpd + rmpc |
| Screenshots / recording | grim + slurp + satty / wf-recorder |
| Clipboard | cliphist, in rofi with thumbnails |
| Network / Bluetooth | dhcpcd / bluetui |
| Torrents | Transmission (GTK) |
| Office | LibreOffice + zathura |
| Level pop-up | eww, showing pre-drawn pictures (avizo replaced: it did not draw reliably, 18 Dec 2026) |
| Wallpaper | swaybg, picked in rofi |
| Brightness | ddcutil over DDC/CI, from user space |
| Terminal tools | fzf, zoxide, eza, bat, ripgrep, fd, delta, lazygit (`lg`), btop, pfetch (owner, 18 Dec 2026: replaces fastfetch) |

- **Clock:** 12-hour with seconds; the date as a short weekday and dd/mm (`Wed 16/12 9:41:07 PM`).
- **Folders:** standard names. Screenshots go to `~/Pictures/Screenshots`, recordings to `~/Videos/Recordings`; both are also copied to the clipboard.
- **Idle:** the screen never locks or blanks on its own.
- **Not wanted:** night light, do-not-disturb, chat apps, weather, quick settings, a downloads tracker, notes, a theme switch.

## Features (small scripts)
- **Media:** one mpv window reused; music and any MPRIS player controlled from the keys and the bar's play/pause sign.
- **mpv:** any format, GPU decoding with automatic CPU fallback, the high-quality profile, display-resample for 144 Hz, a 1 GiB / 512 MiB in-memory cache so seeks inside it skip the disk, resume where stopped.
- **Screen:** OCR of a region to the clipboard (tesseract, English and Arabic); a rofi picker for screen sharing.
- **Everyday:** a timer and stopwatch; a calendar in the clock's tooltip.
- **Files:** shrink or convert a picture or PDF (`shrink FILE`); a drives notice with open and safe eject (udiskie).
- **System:** a key-help sheet generated from the Sway config; a Bluetooth pop-up.
- **Lights and cooler display:** the MSI Mystic Light board, the Redragon K617, the card's logo and the cooler display (USB 1a2c:4184).
  - Monitor on: every light steady Void green `#478061` at 50 %; the cooler display shows the CPU temperature.
  - Monitor off or asleep: all of it off at the same moment. No transitions, no cycling.
  - Locked: the monitor turns off 5 s after locking; a key wakes it and the lights with it; left alone, it goes off again after 5 s.
- **Wallpapers (owner, 18 Dec 2026):** 94 dark, apocalyptic old-master works (public domain or CC0), downloaded once when the ISO is built (`iso/wallpapers`), cut to 1920 × 1080 and installed into `~/Pictures/Wallpapers`; the PC never downloads them. The picker keeps only thumbnails, and a deleted picture leaves nothing behind. No image files in the repo.

## Keys (Super, plus Sway's defaults)
- **Apps:** Super+D apps, Super+C calculator, Super+V clipboard, Super+/ key help.
- **Screen:** Super+S region (then satty), Super+Shift+S full screen, Super+R record (resize moves to Super+Shift+R).
- **Lock and power:** Super+Escape lock, Super+Shift+E power menu.
- **Sound:** Super+- / Super+= volume, Super+0 mute, Super+[ ] \ music.
- **Brightness:** Super+Shift+- / Super+Shift+= (they replace Sway's scratchpad key).
- **Focus:** the window under the pointer has the focus (owner, 18 Dec 2026).
- **Bluetooth:** Super+Shift+B.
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
- **Fonts:** IBM Plex Sans for the interface, IBM Plex Mono for the bar, Fira Mono for terminals, IBM Plex Sans Arabic for Arabic. Packaged fonts only.
- **Cursor (18 Dec 2026):** Adwaita's black cursor, the only cursor theme Void packages; it suits the pitch-black ground, and a recoloured one would need a build pipeline and files no package provides.
- **Icons:** each app's own icon; folders and file types from Papirus, folders grey.
- **Lock screen:** the wallpaper dimmed, a square password field and nothing else (no quote: owner, 18 Dec 2026); a wrong password just clears the box.
- **Launcher:** an empty field, no words (owner, 18 Dec 2026).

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

## Lessons from corrections (18 Dec 2026)
Each rule comes from something the owner had to point out.
- **A visual request is done only when the screen proves it.** Each one gets a measured check in `tools/audit-shots.py` (position, size, colour), seen failing on the old screen and passing on the new one. The green lock stars were "done" in a file but grey on screen.
- **gtk.css outranks an app's own CSS.** Colours and sizes for GTK apps (the lock field's stars and caret) go in `home/.config/gtk-3.0/gtk.css`, or they silently lose.
- **Edges line up with the windows.** The bar's first and last ink sit on the windows' frame columns, x 8 and 1911; a new surface's edges are checked against them.
- **Keys are tested by pressing them in the installed Firefox.** A page handler must claim (`preventDefault`) every key it acts on: Firefox's own Esc action cancelled the move to today.
- **A failed ISO build can leave /proc, /sys and /dev mounted in its folder.** Unmount (`findmnt -R`) before removing it; never `rm -rf` a build folder blind.
- **Shipped files never name another project or distribution, not even in a comment** (two sysctl comments credited other distributions' values). Sources belong in `docs/`, never in `rootfs/`, `home/`, `install/` or `iso/`; the whole-word name scan runs before every commit that touches them.
- **Before reporting, every request is checked against its proof**: a list of what was asked, each with the command, screenshot or check that shows it.

## Found on the final clean install (19 Dec 2026)
- **A tool that repoints missing folders runs after they exist.** `xdg-user-dirs-update` set Documents, Downloads, Music and Videos to the home folder because they did not exist yet; `install/user.sh` now makes the five first.
- **Firefox's first start on screen opens only what was asked for.** The password extension's welcome tab covered the learning site; setup's hidden first start now waits until both extensions are installed.
- **Hidden means hidden.** `#panel button { display: block }` outranked `button[hidden]`, so the puzzle's finish showed before the puzzle was solved. The site uses one `[hidden] { display: none !important; }`.
- **Unattended chains wait for success, not for any end.** A chain that waits for a build's `EXIT` line must require `EXIT 0`: stopping a build also writes an `EXIT` line.
- **Every key binding is placed by position** (`bindsym --to-code`): with ع active, letter-bound shortcuts did nothing. Toggles also get `--no-repeat`.
- **Text that changes width gets a fixed width** (the clock as wide as 10:00:00 AM, the layout as wide as EN), so a chunk's edges never move.
- **One owner per screen layer.** Sway's own background covered the wallpaper after a reload; only the wallpaper script draws the background now.
- **A shortcut that hides focus must give it back.** An opened answer kept focus and swallowed the Enter meant for finish.
