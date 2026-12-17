# ma: decisions

All decided with the owner on 16 Dec 2026, unless a line says otherwise. ma is a fresh start built on
what FK 1.0 taught (the study is in `~/repos/FK1.0-DISSECTION.md`). Nothing from FK is copied in except
lesson text, and nothing FK-specific stays in it.

## Non-negotiables for the build (owner, 17 Dec 2026)
1. **Zero layout defects.** No alignment, spacing, layout or border problem may ship; the GRUB box is the example. Every real screen is measured against the approved design by script, and fixed without asking the owner to look.
2. **Zero problems.** No warnings, errors, instability, build issues, unclean or unoptimised code, or unreliable methods. It is the owner's daily driver and must work 100 %.
3. **Precise, token-efficient, solid work.**
3a. **A clean, unbranded system (owner, 17 Dec 2026, non-negotiable).** The installed PC and the ISO read as if Void built them: no project or outside name anywhere (not the repo's name, not the design's, not any earlier project's), no planning notes, no history. Only what runs is installed. Code is clean, structured, precise and fast. Plain names, checked against Void's packages. Before release, the ISO and a test install are scanned from the Mac for any such word; no scan script exists in the repo or on the PC.
4. **Run rules (17 Dec 2026):**
   - Everything gets finished, even if it takes longer than 12 hours.
   - Parts that need the real PC (GPU, 144 Hz, RGB, cooler, Steam) ship with a one-command test the owner runs on the PC at the end.
   - Each milestone is merged to main once all its checks pass.
   - The Void logo stays in the repo; the owner will ask the Void project before sharing widely.
5. **Survives updates (17 Dec 2026):**
   - Firefox is hardened by enterprise policy (`system/etc/firefox/policies/policies.json`).
   - Every setting lives where xbps updates never overwrite it (/etc policy files, our own config folders, xbps.d `noextract` and `preserve` where needed). No package-owned files are edited.
   - A full `xbps-install -Su` in the VM is part of the checks: the system must come back clean after it.
6. **Original target:** Target: all done in about 12 hours of uninterrupted work.

## What it is
- A system for one machine, the owner's own PC. Only two hard rules: **pure speed** and **rock-solid**.
- **Keep our own code to the bare minimum.** Use stock, maintained apps, set up case by case.
- **Never again:**
  - our own versions of upstream apps (no patches);
  - numbered request tags in code or docs;
  - giant docs;
  - background services nobody chose.

## Hardware
- **The PC:** AMD Ryzen, MSI board, RX 9060 XT (16 GB), wired network.
- **Monitor:** one LG at 144 Hz, **1920×1080** (corrected by the owner, 16 Dec 2026; I'd assumed 2560×1440).
- **herdr:** added (16 Dec 2026). It comes from herdr's official GitHub release (`herdr-linux-x86_64`, v0.9.5, Apache-2.0), an exception to "Void repos only", like Claude Code.
- **Wallpapers:** 200, mixing Japanese art, anime, pixel art and especially Renaissance-style paintings.
  - The repo and ISO ship NO image files, only links and credits. The picker downloads each to the owner's PC for personal use.
  - Prefer public domain (Wikimedia) and sources whose terms allow personal downloads.
  - Pre-scaled to 1080p and cached for instant loading; adding a new one must be quick.
- **Fastfetch:** fastfetch's full `void` logo in our colours (changed from `void2_small`, 16 Dec 2026). No user/host line and no colour strip.
- **Design direction:** D, "Ensō" (chosen 16 Dec 2026), now being refined for 1080p. Nothing is built until the owner approves the design fully.
- **Keyboard:** Redragon K617, 61 keys, with no Print key and no media keys.
- **Test machine:** an Apple M1 Mac with 8 GB, running the PC's ISO under emulation in QEMU (from Homebrew).

## Base
- **Distro:** Void Linux, standard glibc build.
  - Rejected: Fedora Atomic, openSUSE Aeon, NixOS, Fedora Workstation, Debian 13, Ubuntu 26.04, Mint, CachyOS, Pop!_OS, Bazzite.
- **Snapshots:** none. The owner won't tinker with the system, and expects the distro to handle updates and security.
- **Packages:** Void's official repos only. No Flatpak.
- **Updates:** by hand only (`xbps-install -Su`).
- **Installer:** our own ISO, built with Void's `void-mklive`.
  - It asks only for user name, password and disk, and has no default disk.
  - Timezone fixed to Asia/Dubai. The disk is wiped.
- **Login and encryption:** auto-login, no disk encryption (risk accepted).
- **Boot:** quiet and fast. GRUB stays hidden unless a key is held, and when it shows it matches our colours exactly (changed by the owner, 16 Dec 2026). Nothing autostarts beyond the bar and services.

## Desktop
- **Windows:** Sway on Wayland, lightest possible. Thin borders, gaps, no animations.
- **Workspaces:** 3. Games open on workspace 3. The monitor is fixed at 144 Hz.
- **Keyboard layouts:** US + Arabic, switched with Alt+Shift.
- **Apps:**

| Job | App |
|---|---|
| Terminal | foot (accepts: no ligatures, no Arabic text shaping); never Kitty or anything Kitty-related |
| Browser | Firefox |
| Editor | Neovim, own small config (~10 plugins) |
| Bar | Waybar: workspaces, date, clock, mpd music, sound, keyboard layout |
| Launcher | rofi + rofi-calc (Qalculate, currency included) |
| Notifications | fnott |
| Lock | gtklock, styled (the swaylock ring is rejected); swayidle |
| Idle | never locks or blanks on its own |
| Files | Thunar |
| Sound | PipeWire + wiremix |
| Night light | none |
| Steam | Void's package (multilib); no gaming extras |
| Video / pictures | mpv / imv |
| Music | mpd + rmpc, shown and controlled in Waybar |
| Screenshots | grim + slurp + satty; wf-recorder for recording |
| Clipboard | cliphist + rofi thumbnails (`cliphist-rofi-img`; thumbnails must look good) |
| Network | dhcpcd only |
| Bluetooth | bluetui |
| Torrents | Transmission (GTK) |
| Office | LibreOffice + zathura |
| Chat | none |
| Volume pop-up | avizo (replaced wob, 16 Dec 2026, to show icons) |
| Wallpaper | rofi picker (azote dropped, see round 5) |
| Dotfiles | GNU Stow, linking into this repo |
| Claude Code | official native installer |

- **Clock:** 12-hour with seconds. The date is a short weekday plus dd/mm, with no year (e.g. `Wed 16/12 9:41:07 PM`).
- **Folders:** standard capitals. Screenshots go to `~/Pictures/Screenshots`, recordings to `~/Videos/Recordings`, and both are also copied to the clipboard.
- **Backups:** none in the system.

## Our own features (small scripts only, no patches, ever)
- **Upstream apps:** never patched. Small scripts of ours are allowed only for the features below.
- **Media:**
  - new videos open in the mpv that's already running;
  - Waybar's mpris module shows "now playing" for any player, beside mpd;
  - stock Syncplay 1.7.6 with mpv, its window themed.
- **Screen:**
  - OCR of a screen region to the clipboard (tesseract, English + Arabic);
  - a rofi picker for screen sharing (stock portal).
- **Everyday:**
  - a timer and stopwatch (rofi, plus a notice when done);
  - a calendar on the clock, using Waybar's built-in tooltip.
- **Files:**
  - shrink or convert a copied picture or PDF;
  - archive actions in Thunar (unpack, pack) through its custom actions, with no PDF menu;
  - a drives menu: a notice on plug, open, safe eject (udiskie).
- **System:**
  - a key-help sheet (rofi, generated from the Sway config);
  - (quick settings removed in round 5: a Bluetooth pop-up key instead);
  - real monitor brightness over DDC/CI (ddcutil).
- **File dialogs:** the stock GTK dialog, themed.
- **Lock screen:** gtklock, Omarchy-style. Just a password box over our wallpaper, dimmed; the box and everything in it in our colours exactly.
- **Lights and cooler display:** FK 1.0's `kawa-rgb` work, cleaned up, fixed, faster and simpler. Devices: MSI Mystic Light board, Redragon K617, the Gigabyte card's logo, and the cooler display (USB 1a2c:4184).
  - **The lights follow the monitor.**
    - Monitor on: every light steady Orange `#f37420` at 50 %, and the cooler display shows the CPU temperature.
    - Monitor off: every light and the cooler display off, at the same moment.
  - **Locked:** the monitor turns off 5 s after locking.
    - A key press wakes it, and the lights come back with it, even before unlocking.
    - Left alone, it goes off again after 5 s (my default).
  - **Sleep:** everything off.
  - **Never:** transitions, animation or cycling.
  - **Control:** the monitor turns off only through this rule. No key or button for it.
- **Terminal:** foot at a fixed, very light transparency. No toggle.
- **Not wanted:**
  - do-not-disturb, so Super+N is dropped;
  - chat apps: Stoat is used in Firefox, accepting the loss of sound sharing;
  - weather, and the memory tile;
  - the downloads tracker, notes, sound sharing in calls, hiding notices while sharing, writing an ISO to USB;
  - the git picker, crash note, to-do notices;
  - the system menu with undo, the dojo sandbox, the app inventory, home tidy, the theme switch, carry-across-wipe, Prowlarr, night light, and the recording countdown.

## Keys (Super key; Sway's default bindings, plus these)
- **Apps:** Super+D apps, Super+C calculator, Super+V clipboard.
- **Screenshots:** Super+S region (then satty), Super+Shift+S full screen.
- **Recording:** Super+R starts and stops it. Resize moves to Super+Shift+R.
- **Lock and power:**
  - Super+Escape locks.
  - Super+Shift+E opens a rofi power menu.
- **Sound:** Super+- / Super+= change the volume, Super+0 mutes, and Super+[ ] \ control music.
- **Brightness (my default, 17 Dec 2026):** Super+Shift+- / Super+Shift+=. They replace Sway's scratchpad key.
- **Bluetooth pop-up:** Super+Shift+B.
- **Wallpapers and learning:** opened from the launcher ("wallpapers", "learn"); no key of their own.

## Look
- **Dark only.** All colours come from Sanzo Wada's *A Dictionary of Color Combinations* (combinations 46 and 190):
  - ground: Black `#111314`;
  - words: Ivory Buff `#ebd3a2` (12.8 : 1);
  - accent: Orange `#f37420` (6.5 : 1).

  Panels, lines and quiet text are blends of these only.
- **Fonts:** Inter for the interface, IBM Plex Mono for code, IBM Plex Sans Arabic for Arabic. Packaged fonts only.
- **Apps:** GTK and Qt apps fully matched to the palette.
- **Icons:** each app's own official icon. Folders and file types come from Papirus, with folders in orange.
- **Cursor:** an open cursor theme recoloured with its own build tool.

## Learning site
- **Rule (16 Dec 2026): every tool in the system is intentional and taught.**
  - Each program installed has a reason in this file, and a lesson that teaches it.
  - Before the build, list every program against the lessons and close any gaps.
  - lazygit is kept, opened by typing `lg`, themed, with a lesson.
  - So are the other terminal tools: fzf, zoxide, eza, bat, ripgrep, fd, delta, btop and fastfetch.
- **Form:** one offline website of static files, opened in Firefox from rofi ("learn"). Same look as the desktop.
- **Order:** Linux and the system, then programming, then typing, then chess.
- **Programming:** Python, Bash, Lua, git, Neovim, SQL, the web, Textual, C and Rust, plus the agents track, weekly projects and Harmony.
- **Lessons:** read, then exercises with the answer hidden until revealed. Nothing checks the work.
- **Review:** "Had it" / "Missed it" buttons; misses come back after 1, 3, 7 and 14 days. Progress is kept on this PC only.
- **Pace:** one day at a time.
- **Scores:** no scores or streaks. The one exception is typing speed feedback.
- **Content:** FK's programming lessons lightly edited, and the system part written fresh for Void + Sway + runit. Every FK-specific thing is removed.
- **Typing:** lessons by stage, with speed feedback.
- **Chess:** lessons, puzzles, games and review against Stockfish in the browser (WebAssembly, GPL), offline.

## Design round 5 decisions (16 Dec 2026)
- **Quick settings:** removed entirely. A shortcut pops up the Bluetooth menu (bluetui in a floating foot window), proposed on Super+Shift+B.
- **Volume and brightness:** design A for both.
  - In the bar: volume is a hairline lit to the level; brightness is a horizon with a mark. Brightness lives in the bar only.
  - Both wob levels appear in the same place.
- **Lesson body text:** Wada Sulpher Yellow `#f5ecc2` (kept from round 4).
- **Highlight:** no grey box behind a chosen item; the chosen item's text looks lit up instead.
- **Bar:**
  - The gaps around the bar match the gaps between windows.
  - No song info. A small pause button on the left while media plays, which turns into a resume button when stopped.
  - The workspaces get a new, cuter, simpler design.
- **Calculator:** the typed text is centred in its box.
- **Wallpaper picker:** back to rofi, cooler, more minimal and compact. azote dropped by the owner after seeing it themed.
- **Lock while typing:** solid, rounded `*` characters instead of squares. The box is more compact and squarer, slightly transparent so the wallpaper shows through.
- **Fonts:** the owner dislikes the boot menu entries' font, herdr's space names, and the power menu's font. A better font choice is needed.
- **Music player:** rmpc must be shown.
- **Workspaces:** 1–3 always shown. Each extra workspace the owner creates adds a dot while it exists and vanishes when empty and left. The group stays centred. Style: capsules. The active one is a short orange pill; the others are dots (ink when they hold windows, faint when empty).
- **Chess pieces:** Chessnut (Apache 2.0, Alexis Luengas, credited). White in Ivory Buff; black in Wada Black with an ink-muted outline.
- **Lock password box:** capsule-shaped to match the workspaces, more transparent and blended with the wallpaper.
- **Bar shape (16 Dec 2026):** the bottom bar becomes a capsule (round ends), with the gaps around it reduced a lot (they still looked exaggerated at 8 px). The owner asked for a little more flair throughout, inspired by another look at unixporn.
- **Round 6 answers (16 Dec 2026):**
  - **Shape rule:** capsules mean "always there" (bar, lock, workspaces); square corners mean "pop-up".
  - **Use more capsules** wherever they fit, especially a pill-shaped redesign of the volume and brightness pop-ups.
  - **Lock:** a short funny Kafka line above the box instead of a clock (source cited).
  - **Bar:** text stays IBM Plex Mono; the ends are flush with the window edges.
  - **Precision:** every element measured to the exact pixel.
  - **Research:** look into UI/UX practice to improve the experience and find what was missed.
  - **Brightness colour:** not answered. Default to Ivory Buff like volume, since the icon already tells them apart.
- **Round 7 answers (16 Dec 2026):**
  - **Accepted:** pill level pop-ups, but redesigned properly (symmetrical, coherent; the round-7 ones were "super ugly").
  - **Accepted:** the wrong-password state, plus a recording dot on the LEFT side of the bar, aligned and centred properly. The centre stays clean, workspaces only.
  - **Dropped:** the first-run notice and key hint.
  - **Launcher:** no greeting with a name. A nameless line like "what now?" is allowed if the empty states are approved.
  - **Friendly lines:**
    - Kept: the lock's "not quite. again?" after a wrong password, and the launcher's empty-field placeholder "what now?".
    - Rejected: the launcher no-match line, the clipboard empty line, the calculator error line, and the hint line under "what now?".
  - **Not accepted:** the learning site's capsule buttons and open code wells (the owner didn't select them), and open boxless notices. Both go back to round 6.
  - **'More alive':** the current level is enough.
- **Round 8 answers (16 Dec 2026):**
  - **Wrong password:** no message at all; the box just clears. "not quite. again?" is dropped because stock gtklock can't show it.
  - **Level pop-up:** design A, with the icon and the level line side by side on one line inside the pill, aligned and spaced properly. Its corner radius is exactly the bottom bar's radius.
  - **Workspace dot gap:** 11 px.
  - **Level pop-up build (round 9):** our script pre-draws each state as an image, in 5 % steps (63 files, rsvg-convert from librsvg-utils), and avizo shows it with its own frame transparent. avizo can't draw the side-by-side layout or a 16.5 radius itself. Untested on Sway until the build.
- **Round 10 answers (17 Dec 2026):**
  - **Recording:** no word "rec". Just the red dot and the timer, centred together, on the left side of the bar to the right of the clock.
  - **Spacing:** I pick the bar and overall spacing from a recognised professional standard (cited).
  - **Transparency:** the bar is see-through like the windows. Windows and bar are both only slightly see-through, so the wallpaper shows as a faint hint.
  - **Lock quote:** upright, not italic, in the `muted` colour.
  - **Accepted:** calculator result 24 px; learning-site menu rows 17 px.
- **Round 11 answers (17 Dec 2026):**
  - **Spacing:** Material Design's 8dp grid (m2.material.io spacing methods, read 17 Dec 2026).
  - **Bar gap to the screen and windows:** 4 px. The owner left it to me. The 8 px version read as too much to the owner earlier, and the grid allows 4 for fine detail.
  - **Opacity:** 98 % for windows, bar and pop-ups.
- **Round 12, the last design round (17 Dec 2026):**
  - Tighter bar spacing.
  - Equal inner padding (top/bottom, left/right) in every framed container. The owner noticed the GRUB box's first entry sat further from the top than the last did from the bottom.
  - A strict pixel-perfect, coherent pass over the whole system.
  - More flair, pre-approved by the owner "as you see fit".
- **Round 12 approval (17 Dec 2026):** approved with small fixes.
  - Remove the ensō mark. The only logo is the official Void Linux logo in our colours.
  - A full re-measure covering every surface.
  - Pop-ups are centred on the whole screen (rofi's default). Kept, and the owner was told.
- **DESIGN APPROVED (17 Dec 2026):** Ensō, final round D13 (988 checks pass, all 308 surfaces covered).
  - Thunar keeps the Papirus orange folders, a knowing exception to "one orange = here".
- **Level pop-up:** avizo 1.3 (Void) replaces wob. It shows our own volume and brightness icons above a level bar in our style, in one place.
- **Typing figures:** speed, accuracy and time are all shown (the owner widened the exception to 'no scores').
- **Fonts (decided):** IBM Plex Sans for the interface (menus, GRUB, launcher, notices; replaces Inter). Fira Mono for the terminal, which also covers herdr, Neovim and rmpc (Void: font-fira-otf).

## Gap fixes from the tools inventory (17 Dec 2026)
These are technical defaults I chose; the owner may override any of them.
- **Seat manager:** seatd 0.9.3, so Sway runs without a full login manager. It's lighter than elogind. If Steam or Flatpak-free apps need logind features, elogind is the fallback.
- **dbus** (system and session): needed by PipeWire, portals, notices and Bluetooth.
- **Screen sharing:** xdg-desktop-portal-wlr 0.8.5. The screen-share picker stays, as decided.
- **Wallpaper setter:** swaybg 1.2.2.
- **Level pop-up images:** drawn with librsvg's `rsvg-convert`.
- **Calculator:** libqalculate 5.13.2, which rofi-calc uses.
- **Music keys:** mpc 0.35 drives mpd (Super+[ ] \). playerctl 2.4.1 drives other players (Firefox, mpv). Waybar's pause/resume follows whichever is playing.
- **Idle:** swayidle's only job is turning the monitor off 5 s after locking. The screen never locks or blanks on its own.
- **Sleep:** Void's own `zzz` (part of runit-void), from the power menu. Lights and cooler go off first.
- **Programming tools:** installed from the start, so every lesson works offline: gcc, make, gdb, valgrind, Rust, Python with uv, PostgreSQL client and server (service off until a lesson starts it), Lua 5.4, tldr.
- **Superseded wording:** where earlier lines say wob, Inter or IBM Plex Mono, the later decisions win: avizo; IBM Plex Sans for the interface; Fira Mono for the terminal; IBM Plex Mono for the bar.

## Build notes (17 Dec 2026)
- **Bar level lines:** volume and brightness are drawn as pre-rendered pictures in 5 % steps, using Waybar's `image` module, the same method as the level pop-up. Exact pixels, no visual change from the design.
- **Brightness:** ddcutil from user space, not the ddcci-dkms kernel module, so kernel updates can never break it.
- **Drivers and codecs (17 Dec):** AMD per Void's AMD page (firmware incl. CPU microcode, mesa, radeon Vulkan, `mesa-vaapi` for GPU video decoding); the 32-bit stack and Proton's open-file limit per the steam package's README.voidlinux. Codecs come with ffmpeg (pulled in by mpv, used by Firefox).
- **mpv (17 Dec, owner: "most critical"):** any format, high performance, fast seeking. GPU decoding with automatic CPU fallback, high-quality profile, display-resample for 144 Hz, a 1 GiB / 512 MiB in-memory cache so seeks inside it skip the disk, resume where stopped. `home/mpv/.config/mpv/mpv.conf`.
- **Performance extras (17 Dec, owner):** none. No zram, no gamemode; stock Void.

## Done for v1 (checklist, all must pass)
- **Install:** the ISO installs cleanly in the Mac VM and asks only for name, password and disk.
- **Apps:** every chosen app works.
- **Look:** everything looks right, judged by the owner from screenshots.
- **Learning site:** the full course is in: lessons, typing and chess.
- **Speed:** no targets.

## How we work
- **Plan, then long runs.** I stop for the owner's review after each milestone.
- **Git:** a work branch, merged to main at each milestone the owner approves.
- **Choices:** every option shown states what the owner gives up.
