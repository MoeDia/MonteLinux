# Lessons
Each rule comes from a correction by the owner or an incident; the newest are last.

## From corrections (18 Dec 2026)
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

## Found on the PC (19 Dec 2026)
- **In a udev rule every ATTRS must match the same parent device.** The USB ids sit on one parent and the interface number on another, so the lights' rules never matched; the interface's `modalias` holds both.
- **udev ignores a group that does not exist when it reads its rules.** The group is made at install, before the boot image, which carries the group list too (`/etc/dracut.conf.d/10-hostonly.conf`).
- **An LED is not a screen.** A screen's colour numbers sent straight to LEDs look blue; a light's colour is matched by eye on the real device.
- **A device's answer is not its effect.** The cooler display took every "off" and showed 99, then went dark 3 s late; what a device does is seen on the device, and timed there.
- **A background program inherits every open lock.** The level pop-up's program kept brightness's lock for good, so the second press waited for ever; locks are closed (`9>&-`) for anything that outlives the script.
- **A sign comes from a named font.** ⏸ fell to a colour emoji font and ▶ to another, so they differed in size and place.
- **Tests run in a sealed desktop, never on the owner's screen.** A test menu took their typing and a test's `pkill` stopped their wallpaper.
- **A setting given to Sway while it runs is lost at its next reload.** The 144 Hz mode was set by a script at start, so each reload fell back to 120 Hz; it now stands in Sway's config.
- **"Nothing flickers" is measured, frame by frame.** Each surface is recorded while it opens and the frames compared: everything must arrive in one change. Waiting for the whole list (`-sync`), icons drawn at their size beforehand, and updating a window in place instead of reopening it removed every late step.
- **What must never be seen is never started first.** The bar drew for 40 ms before the lock; now the lock starts the rest.
- **A program that starts helpers must also end them.** Waybar ends its scripts on SIGINT and SIGUSR2, not on SIGTERM.
- **Look at each window without the keys too.** Thunar's chosen file was right with the focus and black without it.
- **Each program reads its own font syntax.** A fallback list that foot understands gave the notices a letter size of 0; fallbacks belong in `/etc/fonts/local.conf`, for every program at once.
- **A speed measured once is not a speed kept.** A mirror won the 4-second test at 22 MB/s, then gave 0.2 MB/s for ten minutes; the installer now watches the download and changes mirrors.
- **The copy of a folder brings its mode.** `cp -a home/. ~/` made the home folder 775; the mode is set after the copy.
- **Look at a fresh install, not only at this PC.** The welcome box and the pink app showed only where nobody had been before.
- **Test the mouse as a person uses it.** Menus picked only on a double click, and the bar answered only on the letters; keys-only tests saw neither.
- **A state file read and written by clicks needs a lock.** Two quick clicks read it half written, and the calendar went to the year 0.
- **What looks active must be active.** A menu had the keys, but the close key still meant the window behind it.
