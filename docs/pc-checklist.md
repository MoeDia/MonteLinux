# The PC checklist (19 Dec 2026)

Everything to check on the real PC before the final ISO. Tick a box only when you saw it
work. When something fails, write down what you did, what you saw and what you expected; the
session fixes it, proves it on this screen, then you tick it.
Commands go in a terminal (Super+Enter). Lines starting with `sudo` ask for your password.

## 0. Before the first session on the PC
- [x] Network cable in; `ping -c 3 voidlinux.org` answers.
- [x] Your git name and email: `git config --global user.name "…"` and `git config --global user.email "…"`
      (GitHub's private "noreply" address from github.com/settings/emails keeps your real one out).
- [x] A key for GitHub: `ssh-keygen -t ed25519`, then `cat ~/.ssh/id_ed25519.pub`. Paste it at
      github.com/settings/ssh/new (in Firefox). `ssh -T git@github.com` greets you by your user name.
- [x] `mkdir -p ~/repos && git clone <this repo's SSH address from GitHub> ~/repos/ma && cd ~/repos/ma`.
- [x] `claude` starts and you log in.
- [x] `sudo xbps-install -S shellcheck`, then `make check` ends with "make check: all passed".
- [x] Start Claude Code in `~/repos/ma`. It reads `CLAUDE.md` and reminds you about updates.

## 1. The install itself (from memory, or on the final ISO)
- [ ] The USB stick boots on UEFI. The live screen asks only: name, computer name, password
      twice, the disk, then a last page that starts on "Go back".
- [ ] A wrong or taken name is refused. Mismatched passwords are asked again.
- [ ] The install ends with "press Enter to restart"; the PC starts from the disk.
- [ ] The firmware's boot menu (F11 on MSI boards) lists the entry "void".

## 2. Starting up
- [ ] No GRUB menu and no text on the way: black, then the lock screen. The desktop and the bar never show before the password.
- [ ] Hold Esc (or Shift) while the PC starts: GRUB shows in black, grey and green, square, with IBM Plex text.
- [ ] Time from power button to the bar showing (write it down): ____ s.
- [ ] Ctrl+Alt+F2 shows a plain login; Ctrl+Alt+F1 returns to the desktop. F3 to F6 show nothing.
- [x] `cat /proc/cmdline` contains `quiet loglevel=3 mitigations=off split_lock_detect=off nowatchdog nmi_watchdog=0 preempt=full`.
- [x] `uname -r` starts with `6.18`.

## 3. Hardware and drivers
- [x] Screen: `swaymsg -t get_outputs | grep -i current` shows 1920x1080 at about 144 Hz.
- [ ] Movement looks 144 Hz smooth (drag a window; scroll in Firefox).
- [ ] Graphics: `sudo dmesg | grep -i amdgpu | grep -iE 'error|fail'` prints nothing.
- [ ] Firefox → `about:support` → Graphics shows WebRender (hardware), not "Software".
- [ ] Video decoding on the card: play a 1080p or 4K file in mpv, press `i`: the stats name `vaapi` as the decoder.
- [x] CPU: `cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_preference` prints `performance`.
- [ ] Microcode: `sudo dmesg | grep -i microcode` shows it loaded.
- [ ] CPU temperature: `cat /sys/class/hwmon/hwmon*/temp1_input` (one shows the CPU in thousandths of °C).
- [ ] Network: `ip -br addr` shows the cable's address; it comes back after unplugging and replugging.
- [ ] Brightness: Super+Shift+= and Super+Shift+- change the LG monitor's brightness, and the pop-up shows the level.
- [ ] Keyboard: every key types; Alt+Shift switches EN ⇄ ع; the bar shows EN or ع.
- [ ] Mouse: pointer, scroll, the window under the pointer gets the focus.

## 4. System health
- [x] `ls /var/service` lists exactly: agetty-autologin-tty1, agetty-tty2, bluetoothd, chronyd,
      dbus, dhcpcd, lights, nanoklogd, seatd, socklog-unix, turnstiled, udevd.
- [ ] `sudo sv status /var/service/*`: all `run`, and their uptimes match the time since start (no restarts).
- [x] Your own services: `sv status ~/.config/service/*`: dbus, mpd, pipewire, turnstile-ready all `run`.
- [ ] Errors since start: `sudo dmesg --level=err,warn` (write down any line) and
      `sudo grep -iE 'error|fail' /var/log/socklog/everything/current | tail -30`.
- [ ] Sway, the bar and the apps leave no errors: `grep -iE 'error|warn' ~/.local/state/sway.log`.
- [x] Time is right and synced: `chronyc tracking` shows "Leap status : Normal"; the clock is Dubai time.
- [x] `findmnt /tmp` shows tmpfs.
- [x] `sysctl vm.max_map_count vm.dirty_bytes vm.dirty_background_bytes` prints 1048576, 268435456, 67108864.
- [x] `echo $MESA_SHADER_CACHE_MAX_SIZE` prints 12G.
- [ ] Packages are consistent: `sudo xbps-pkgdb -a` prints nothing; `xbps-query -O` lists no orphans.
- [ ] At rest with nothing open: `free -h` used memory ____; `btop` shows the CPU near 0 %.
- [x] Nothing listens to the outside: `ss -tlnp` shows only 127.0.0.1 addresses (mpd 6600; 8417 once the site is open).

## 5. How the desktop looks
- [ ] The bar: three chunks along the top (workspaces, the clock, the rest), framed like windows.
      Their outer edges line up with the windows' frames.
- [ ] Workspaces: open windows on 4, 5, 7 and 9. The left chunk grows evenly in order (1 2 3 4 5 7 9),
      the active one green. Close them: back to 1 2 3. The middle and right chunks never move.
- [ ] Clock: 12-hour with seconds. It never shifts sideways when the time changes width (watch 9:59:59 → 10:00:00).
- [ ] Date: `Sat 19/12`. Hover it: a calendar appears.
- [ ] User name, then the date, then EN or ع. Switching layouts moves nothing else.
- [ ] Media sign: ⏸ while music plays, ▶ when paused, gone when stopped. A click toggles.
- [ ] Recording sign: red ■ with the time while recording.
- [ ] Windows: thin borders, 8 px gaps, the focused border green; no animation.
- [ ] The terminal shows the wallpaper through, dimmed; everything else is opaque black.
- [ ] Square corners everywhere: bar, menus, notices, pop-ups, GTK apps, Firefox, the lock field.
- [ ] Fonts: Plex Sans in apps, Plex Mono in the bar, Fira Mono in terminals; Arabic text
      (a site in Firefox, a file name in Thunar) shows in Plex Sans Arabic, not boxes.
- [ ] Icons: each app its own icon; Thunar's folders grey, file types from Papirus.
- [ ] Every GTK and Qt app is dark (Thunar, Transmission, LibreOffice, zathura, Syncplay, Steam's own look aside).
- [ ] Notices (`notify-send hello`): square, readable, gone after a few seconds.
- [ ] Pointer: Adwaita black, the same size over every app.

## 6. Every key (try each in EN, then again with ع active)
| Keys | Should do | EN | ع |
|---|---|---|---|
| Super+Enter | terminal | [ ] | [ ] |
| Super+D | app launcher (empty field) | [ ] | [ ] |
| Super+C | calculator; `100 usd to aed` gives a currency answer; Enter copies | [ ] | [ ] |
| Super+V | clipboard with picture thumbnails; Enter pastes the chosen one back | [ ] | [ ] |
| Super+/ | the keys list, aligned, in plain words | [ ] | [ ] |
| Super+S | pick a region → satty opens; saved in ~/Pictures/Screenshots and copied | [ ] | [ ] |
| Super+Shift+S | whole screen saved and copied | [ ] | [ ] |
| Super+R | recording on (red sign); again: off, saved in ~/Videos/Recordings and copied | [ ] | [ ] |
| Super+Escape | lock; the monitor goes off after 8 s | [ ] | [ ] |
| Super+Shift+E | power menu: Lock, Sleep, Restart, Power off | [ ] | [ ] |
| Super+Shift+B | Bluetooth pop-up (bluetui), centred | [ ] | [ ] |
| Super+Shift+W | wallpaper picker: opens at the picture in use, title and painter on top, no lines, no search | [ ] | [ ] |
| Super+- / Super+= / Super+0 | volume down / up (stops at 0 and 100) / mute; pop-up each time | [ ] | [ ] |
| Super+Shift+- / Super+Shift+= | brightness down / up; pop-up | [ ] | [ ] |
| Super+[ / Super+] / Super+\ | previous / next / play-pause (mpd, else Firefox or mpv) | [ ] | [ ] |
| Super+Shift+Q | close the window | [ ] | [ ] |
| Super+Shift+C | reload Sway: the wallpaper and the bar stay | [ ] | [ ] |
| Super+H J K L / with Shift | focus / move windows (left, down, up, right) | [ ] | [ ] |
| Super+1…9 / with Shift | go to / move the window to that workspace | [ ] | [ ] |
| Super+B, Super+E, Super+W | split, toggle split, tabbed | [ ] | [ ] |
| Super+F | fullscreen | [ ] | [ ] |
| Super+Shift+Space / Super+Space / Super+A | float / focus floating / focus parent | [ ] | [ ] |
| Super+Shift+R | resize mode (arrows), Enter or Esc to leave | [ ] | [ ] |
- [ ] Holding a toggle key (Super+R, Super+S, Super+D…) fires once, not repeatedly.
- [ ] Holding a volume or brightness key keeps stepping.

## 7. Apps, one by one (open it, do its real job, close it)
- [ ] All at once: on an empty workspace, open one terminal, run `sh ~/repos/ma/tools/apptest-guest.sh`
      and leave the mouse alone. It opens and closes each app; it should print only PASS lines.
- [ ] **foot**: colours, Fira Mono, copy and paste, the prompt.
- [ ] **Firefox**: the first page time after starting (`learn`): ____ s (the VM showed ~40 s). uBlock blocks ads
      (try a news site). Proton Pass is there and signs in. `about:policies` shows the policies active.
      Square corners. A YouTube video plays smoothly at 1080p60 with sound; ⏸/▶ keys control it.
- [ ] Screen sharing: on a video-call test page, share the screen; a picker appears and the share works.
- [ ] **Neovim**: opens fast; plugins present (`:Lazy` shows no errors); `:checkhealth` has no ERROR.
      Language help works in a .py, .rs, .lua, .sh and .c file (hover, errors shown).
- [ ] **herdr** starts and splits panes. **Claude Code** runs inside it.
- [ ] **lazygit** (`lg`) in a repo; **git diff** shows delta's colours.
- [ ] **fzf** (Ctrl+R history, Ctrl+T files), **zoxide** (`z name`), **eza**, **bat**, **rg**, **fd**, **btop**, **pfetch**, **tldr tar**.
- [ ] **Thunar**: opens home; Documents, Downloads, Music, Pictures, Videos exist; right-click a folder →
      pack; right-click the archive → unpack; trash works; rename works.
- [ ] **Transmission**: opens a magnet link from Firefox and downloads.
- [ ] **LibreOffice**: Writer and Calc open, save, reopen a file; dark; menus readable.
- [ ] **zathura**: opens a PDF from Thunar; keys work.
- [ ] **mpv**: opening a second video from Thunar reuses the same window; it resumes where you stopped.
- [ ] **imv**: opens a picture from Thunar; next and previous.
- [ ] **mpd + rmpc**: put music in ~/Music; `rmpc` lists and plays it; the bar's sign follows.
- [ ] **wiremix**: shows the output and mic, and changes volume.
- [ ] **Syncplay**: opens, dark, and joins a room.
- [ ] **Steam**: logs in; a native game and a Proton game install and run at 144 Hz with sound; the game opens on
      workspace 3; quitting returns cleanly.
- [ ] **OCR** (launcher → read text): an English and an Arabic region are copied as text.
- [ ] **Timer** (launcher → timer): 5 minutes gives a notice at the end; the stopwatch starts and stops.
- [ ] **shrink**: `shrink photo.jpg` writes `photo-small.jpg` next to it; `shrink file.pdf pdf-small` works.
- [ ] **Wallpapers**: pick one; it stays after Super+Shift+C and after a restart; deleting the current
      picture from ~/Pictures/Wallpapers leaves black and no error.
- [ ] **Programming tools**: `gcc --version`, `cargo --version`, `uv --version`, `lua5.4 -v`, `node -v`, `psql --version`.
      PostgreSQL stays off until a lesson starts it.

## 8. Lights and the cooler display
- [x] Monitor on: the board, the keyboard and the card's logo are steady green; the cooler display shows the CPU temperature.
- [x] `lights status`: every device `ok`, and the temperature.
- [ ] `check-lights` (its last use: it is removed in § 15): PASS for each device and the temperature.
- [x] Lock (Super+Escape): after 8 s the monitor, every light and the cooler display go dark together.
- [ ] A key brings all of it back, with the temperature; left alone, off again after 8 s.
- [ ] Lock, wait about 6 s, move the mouse before the monitor goes off: the cooler stays lit and nothing flickers.
- [ ] Sleep and wake: everything dark while asleep, back on after.
- [ ] After a restart and after a power off: the lights come back by themselves, green, and the cooler shows the temperature.
- [ ] On the final ISO's first start: the lights work without a restart (the first install's did not).

## 9. Sound and Bluetooth
- [ ] Sound from the speakers or headphones; the right output is the default (`wiremix`).
- [ ] The microphone records (wiremix shows its level).
- [ ] Bluetooth headphones: pair in Super+Shift+B; sound moves to them; the volume keys control them; reconnect after a restart.
- [ ] Sound in a 32-bit game (Steam) and in a Proton game.

## 10. Files, drives, clipboard, screenshots
- [ ] Plug in a USB stick: a notice appears; it opens in Thunar; eject from Thunar is safe (the notice says so).
- [ ] Clipboard: copy text and a picture; Super+V shows both, the picture as a sharp thumbnail.
- [ ] Screenshots and recordings land in the right folders with sensible names and paste into Firefox.

## 11. The learning site (launcher → learn)
- [ ] Home shows `day 1 / 233` and start. Enter starts; the lesson reads well; answers open with a click or Enter.
- [ ] Finish → typing (5 minutes, the clock survives a reload) → finish → chess puzzle → finish → "finished. come back tomorrow."
- [ ] With ع active, typing shows "switch to EN: Alt+Shift" once.
- [ ] The next day it shows day 2 and the next lesson. Left open overnight, it wakes up to the new day.
- [ ] Back and Forward never let you skip or repeat a part.

## 12. Lock, sleep, restart, power off; staying power
- [ ] Lock: the wallpaper as it is, one square field, green stars. A wrong password clears the box; the right one unlocks.
- [ ] Caps Lock on while typing the password: note what happens (decision in § 17).
- [ ] Sleep (power menu): the PC sleeps; any key wakes it to the lock screen; network, sound, the bar's clock,
      Bluetooth and the lights all come back.
- [ ] Restart and Power off from the menu work and take ____ s.
- [ ] The case's power button: note what it does (nothing, or off?).
- [ ] A long day of normal use: no freeze, no crash, no app that has to be restarted; `free -h` at the end ____.
- [ ] A long game session: no stutter, temperatures sane.

## 13. Updates (agreed 19 Dec 2026)
Once a month: close the apps, type `update`, answer `y`, restart, look around. It cleans up after itself
(`decisions.md`, Updates). Neovim's plugins and herdr stay pinned; the BIOS is left alone.
- [x] The settings files this PC changes get no `.new-*` copies (seen with a dummy package).
- [ ] The first real `update`, done together after the bugs: it finishes without errors.
- [ ] After it: `xbps-query -O` and `find /etc -name '*.new-*'` print nothing, `/var/cache/xbps` is empty, and
      `vkpurge list` shows nothing while the old kernel still runs.
- [ ] Restart, then §§ 2, 4, 5 and 8 again.

## 14. Clean and private
- [ ] The scan, typed by hand (no script, and its words are never written in the repo: you give them).
      `sudo grep -rIilE 'WORD|WORD|…' /etc /usr/local /boot ~/.config ~/.local/bin ~/.bashrc ~/.bash_profile ~/.gitconfig --exclude-dir=mozilla`,
      then again with `-w` for the short words. It must print nothing of ours; a word that only
      appears inside an upstream word (such as a driver's name) is upstream's, not ours.
- [ ] Your home has only what you made, the five folders and the dotfiles; no stray files.
- [ ] `ls /usr/local/bin /usr/local/share` shows only the system's own programs and data.

## 15. Remove every checking mechanism (owner, 19 Dec 2026; do this after § 8)
Nothing that checks or tests may ship. The repo's own test tools stay in the repo; none of them reaches the ISO.
- [ ] `src/lights/check-lights`: delete it and its install line in `src/lights/Makefile`.
- [ ] `src/lights/test.c` and the Makefile's `test` targets: keep them out of the ISO (`.gitattributes`
      `export-ignore`, since `iso/build.sh` uses `git archive`), or remove them with `make check`'s lights line.
- [ ] The lights README and `lights.c`'s comment that mention them.
- [ ] The lesson `site/lessons/lights-and-cooler.md`: drop `check-lights` and keep `lights status`
      (it reports, it does not test; confirm with the owner). Then `make site`.
- [ ] `iso/build.sh`'s TEST mode (a serial console for the Mac's VM): remove it; the VM is gone.
- [ ] `decisions.md` rule 7 already says this; `make check` passes; one last grep:
      `git grep -niwE 'check-lights|PASS|FAIL|selftest' -- rootfs home install iso src`.

## 16. The final ISO and after
- [ ] Every box above ticked, every bug fixed and proven, `make check` passes, everything pushed.
- [ ] Build on this PC (`CLAUDE.md`: Building the ISO), write `sha256sum`, copy to a USB stick.
- [ ] Scan the new ISO by hand, as in § 14, over its installer and live root.
- [ ] Choose one, then do it:
      (a) **Reinstall from the final ISO** (recommended): the PC ends exactly as shipped, with no clone, no build
      tools and no session history. You lose what you made on the PC unless you copy it to a stick first.
      (b) **Keep this install**: remove `~/repos/ma`, `/var/tmp/iso`, `~/.claude/projects`, and the build
      tools (`sudo xbps-remove -R squashfs-tools xorriso mtools shellcheck`). It keeps your files, but this PC
      was set up from the earlier ISO plus fixes, not from the final one.
- [ ] Then decide about the GitHub repo (public now), the old working folder and the test VMs on the Mac.
- [ ] **The very last step (owner, 19 Dec 2026):** the repo keeps only what builds the ISO and the system.
      Remove the working files (`CLAUDE.md`, `PROGRESS.md`, `docs/` with this checklist, and the test tools;
      confirm the list first). Flatten git history into one commit by a neutral author, with no
      Co-Authored-By line, and replace GitHub's copy. Then delete the old-history backups on the Mac
      (`~/repos/ma-before-rewrite.bundle`) once you say so.

## 17. Open decisions (each stays as it is unless you say otherwise)
- A Caps Lock warning on the lock screen (off now).
- After day 233 the site stays at 233/233 (could restart, or review from the start).
- Adaptive sync (VRR) for the 144 Hz screen (off now; can help games, can flicker on some monitors).
- uBlock's start-up wait in Firefox, if § 7 shows it is slow.
