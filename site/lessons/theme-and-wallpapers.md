---
id: theme-and-wallpapers
title: The look, and the picture behind
part: system
order: 170
minutes: 11
needs: [launcher]
---

## idea
The desktop has one look, and it is dark. There is no light mode and no switch. The ground is pitch black, text is light grey, and one green, `#62b086`, means "here": the focused window, the active workspace, the chosen row in a menu. Red means live or wrong: a recording, a critical notice, a failed command.

Programs get this look from a few plain settings:

```keys
GTK_THEME=Adwaita:dark      set at login in ~/.bash_profile: every GTK app is dark
~/.config/gtk-3.0           the theme, icons, cursor and font GTK apps read
/etc/dconf/db/local.d       the same defaults, for apps that read dconf
```

```term GTK
the toolkit most desktop apps here are built with, such as Thunar
```

Icons come from a theme called Void, which the `icons` script builds in `~/.local/share/icons/Void`. Each app keeps its own icon. Folders and file types come from Papirus, with the folders in grey, since green is kept for "here". The `update` command runs the script again for you.

The fonts are IBM Plex Sans for windows and menus, IBM Plex Mono for the bar, Fira Mono in the terminal, and IBM Plex Sans Arabic for Arabic. The pointer is Adwaita's black cursor, drawn at 16 pixels by the `pointer` script.

The wallpaper is the picture behind your windows. `Super+Shift+W`, "Wallpapers" in the launcher, or the command `wallpaper` opens rows of small pictures, starting at the one in use. The title and the painter stand on top. Pick one with the arrows and `Enter`. It is set at once, remembered, and set again at every login. The lock screen shows it too.

```term wallpaper
the picture behind your windows
```

The picker shows every `.jpg`, `.png` or `.webp` in `~/Pictures/Wallpapers`. 94 dark old paintings come with this PC, already sized to the screen, each named after its title; their painters are listed in `~/.local/share/wallpapers.tsv`. Add your own picture to the folder and it is there the next time you open the picker, under its file name. Delete one and the next time the picker opens, or at your next login, its thumbnail in `~/.cache/wallpapers` goes too; if it was the one set, it is forgotten.

## example
Add a picture of your own and set it.

```bash
cp ~/Downloads/mountain.jpg ~/Pictures/Wallpapers/
wallpaper
```
```output
the strip of thumbnails opens; "mountain" is among them
Enter on it: the picture is behind your windows at once
```

## exercise
Find out which wallpaper is set right now, without opening the picker. Then check that the IBM Plex fonts are installed.

```hint
The picker writes down its choice in your state folder, `~/.local/state`. Fonts are listed by `fc-list`.
```

```answer
cat ~/.local/state/wallpaper
It prints the path of the picture in use, for example
/home/<your name>/Pictures/Wallpapers/mountain.jpg
fc-list : family | grep Plex
The list includes IBM Plex Sans, IBM Plex Mono and IBM Plex Sans Arabic.
```

## quiz
```quiz
q: Which folder does the wallpaper picker read pictures from?
a: ~/Pictures/Wallpapers
```

```quiz
q: Why are folders grey and not green?
a: Green means "here" (focus, the chosen row); folders are not "here", so they stay grey.
```

```quiz
q: Which command builds the Void icon theme again, and which command runs it for you after an update?
a: icons; the update command runs it after the packages are updated.
```

## mistakes
- Looking for a light mode or a theme switch: there is none. The desktop is dark only.
- Putting a picture in `~/.cache/wallpapers` by hand: the script removes copies with no picture behind them. Put it in `~/Pictures/Wallpapers`.
- Deleting a wallpaper from `~/Pictures/Wallpapers` and expecting the screen to change: the one set stays until you pick another.
- Changing colours inside one app to match: the look comes from the shared settings above. Leave each app on its defaults.

## next
Next, the terminal: the window where you type commands, opened with `Super+Return`.
