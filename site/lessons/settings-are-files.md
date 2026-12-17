---
id: settings-are-files
title: Your settings are plain files
part: system
order: 300
minutes: 13
needs: [what-void-is, home-folders]
---

## idea
This PC has no settings app. Every setting is a line in a text file. You can read it, search it, copy it and change it with any editor.

```term config file
a text file a program reads when it starts, to know how to behave
```

The files live in three places:

- **Your home folder.** `~/.config` holds one folder per program: `sway/config` for windows and keys, `waybar/` for the bar, `foot/foot.ini` for the terminal, `rofi/` for the menus, `fnott/fnott.ini` for notices, `mpv/mpv.conf` for video. `~/.bashrc` sets up the shell. Updates never touch your home folder.
- **`/etc`.** System settings, owned by root: you need `sudo` to change them. When a package update brings a new version of a settings file you changed, xbps keeps your copy (`man xbps.d` explains the details).
- **`/usr/local`.** Files made for this PC alone, outside any package.

A program reads its file when it starts. So after a change, the program must start again or be told to reload:

- Sway: press `Super+Shift+C`.
- Waybar: `pkill -USR2 waybar` tells it to reload its files.
- foot: open a new terminal window.
- Bash: open a new terminal, or type `source ~/.bashrc`.

`~/.bashrc` sources a file called `~/.bashrc.local` if it exists. That file is yours alone: put your own aliases and settings there, and `~/.bashrc` stays as it came.

## example
Find the gaps between windows in Sway's config file.

```bash
rg -n gaps ~/.config/sway/config
```

```output
18:# --- look: 1 px frames, 8 px gaps, one green (the focused window) ----------------
22:gaps inner 8
23:gaps outer 0
```

Line 18 starts with `#`: it is a comment, a note for people that Sway skips. Line 22 sets 8 pixels between windows. Sway can also change a setting for now, without the file: `swaymsg gaps inner all set 24` widens the gaps at once. Press `Super+Shift+C` and Sway reads the file again, back to 8.

## exercise
Give yourself a new command `today` that prints the day of the week, using `~/.bashrc.local`. Then prove it works in a new terminal.

```hint
`date +%A` prints the day. An alias line looks like `alias name='command'`.
```

```answer
nvim ~/.bashrc.local

Add this line, then save and quit with :wq

alias today='date +%A'

Open a new terminal with Super+Return and type:

today

It prints the day, for example Friday. ~/.bashrc read ~/.bashrc.local when the new terminal started.
```

## quiz
```quiz
q: Where are Sway's keys and window rules written?
a: ~/.config/sway/config
```

```quiz
q: You changed Sway's config file. Which key makes Sway read it again?
a: Super+Shift+C
```

```quiz
q: Where do you put your own aliases so the shipped ~/.bashrc stays as it is?
a: ~/.bashrc.local
```

## mistakes
- Saving a change and expecting it to show at once: the program still runs with the old file. Reload it or start it again.
- A typo in Sway's config: on reload Sway shows a bar at the top naming the line. Fix that line and press `Super+Shift+C` again.
- Editing a file in `/etc` without `sudo`: the save fails with "Permission denied". Use `sudoedit /etc/FILE`, which opens your editor with the right rights.
- Changing a file you cannot undo: copy it first, for example `cp file file.bak`.

## next
Next you open files with the right program: Thunar, imv, zathura and LibreOffice.
