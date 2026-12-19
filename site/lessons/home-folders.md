---
id: home-folders
title: Your home, kept in order
part: system
order: 200
minutes: 11
needs: [files-and-paths]
---

## idea
Your home folder, `~`, is the one branch of the tree that is yours. Outside it you can read most things and change almost nothing without `sudo`. Inside it, everything you keep has a place.

When this PC was set up, it made the standard folders: `Desktop`, `Documents`, `Downloads`, `Music`, `Pictures`, `Public`, `Templates` and `Videos`. Programs know them by name, so they put things in the right place on their own:

- `Downloads`: what Firefox, torrents and LocalSend save.
- `Pictures/Screenshots`: every picture taken with `Super+S` or `Super+Shift+S`.
- `Videos/Recordings`: every recording made with `Super+R`.
- `Pictures/Wallpapers`: the pictures the wallpaper picker offers.
- `Music`: what the music player reads; put songs here and they appear in its library.

The command `xdg-user-dir` answers where such a folder is. Scripts on this PC use it, so the folders keep working even if you rename one in `~/.config/user-dirs.dirs`.

```term dotfile
a file or folder whose name starts with a dot; ls leaves it out, so it stays out of sight
```

Your home also holds dotfiles. They are your settings and the programs' own notes, not your documents. The main ones are `.bashrc` and `.bash_profile` for the shell, `.config` for each program's settings, `.local/bin` for the small scripts behind your keys, `.local/state` for logs and remembered state, and `.cache` for copies programs made to work faster, such as the wallpaper thumbnails and the pictures of the volume pop-up. `ls` hides them; `ls -a`, or the alias `la`, shows them.

## example
Ask where the pictures go, then look at the hidden part of your home.

```bash
xdg-user-dir PICTURES
ls -a ~
```
```output
/home/you/Pictures
Desktop  Documents  Downloads  Music  Pictures  Public  Templates  Videos
.bash_history  .bash_profile  .bashrc  .cache  .config  .gitconfig  .local
```
The exact list grows as you use programs: Firefox, for one, adds a dotfolder of its own. `la ~` shows the same names with size, date and owner on each line.

## exercise
Take a screenshot of the whole screen with `Super+Shift+S`. Then, in a terminal, find the new file without opening a file manager: go to the right folder and list it. Last, print the path of your videos folder with one command.

```hint
Screenshots live one level below the folder that xdg-user-dir PICTURES prints.
```

```answer
cd ~/Pictures/Screenshots
ls                         the new file, named by date and time, such as 2026-12-18_09-41-07.png
xdg-user-dir VIDEOS        /home/you/Videos
```

## quiz
```quiz
q: Where does a recording made with Super+R end up?
a: In ~/Videos/Recordings
```
```quiz
q: Why does ls not show .config?
a: Its name starts with a dot, so it is hidden; la shows it.
```
```quiz
q: Where do the small scripts behind your keys live?
a: In ~/.local/bin
```

## mistakes
- Saving your own files inside `.config` or `.local`: they get lost among program settings. Keep them in `Documents`, `Pictures` and the other plain folders.
- Mixing `Music` and `music`: names are case-sensitive, and the music player reads only `Music`.
- Deleting a dotfile to "clean up": a program loses its settings. Read what it is first; the settings lesson explains each one.

## next
Next you copy, move and remove files from the terminal.
