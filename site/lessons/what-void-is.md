---
id: what-void-is
title: What Void is, and where things live
part: system
order: 290
minutes: 14
needs: [files-and-paths]
---

## idea
This PC runs Void Linux. Void is an independent distribution: it is not built on top of another one. It is made by volunteers and kept small on purpose.

```term distribution
a Linux kernel plus the programs, package manager and start-up system chosen to go with it
```

Three things make Void what it is.

- **Rolling.** There are no big version upgrades. Packages are updated one by one as they are ready. You update when you choose, with `xbps-install -Su` (later lesson).
- **xbps.** Void's own package manager. It installs, updates and removes programs from Void's official, signed repositories.
- **runit.** The program that starts the PC's services and keeps them running. Its plain shell scripts are short enough to read.

This PC uses the **glibc** build of Void, the C library most programs expect. The kernel is held on the 6.18 long-term series, so an update never jumps to a new series.

Where things live:

- `/usr/bin`: the programs that packages install. Leave this to xbps.
- `/etc`: system settings, as text files. `/etc/sv` holds one folder per service.
- `/var/service`: links to the services that run right now.
- `/var/log/socklog`: the system's logs.
- `/boot`: the kernel and the boot menu's files.
- `/usr/local`: programs and files made for this PC, outside any package, such as the program behind the PC's lights and this offline course.
- `~/.config`: your own settings, one folder per program.
- `~/.local/bin`: this PC's small scripts, such as `shot`, `level` and `power`.

A rule of thumb: what xbps put there, xbps updates. Your changes go in `/etc`, `/usr/local` or your home folder.

## example
Ask the PC what it is, which kernel it runs, and which services are on.

```bash
grep PRETTY /etc/os-release
uname -r
ls /var/service
```

```output
PRETTY_NAME="Void Linux"
6.18.x_1
agetty-autologin-tty1  bluetoothd  chronyd  dbus  dhcpcd  lights  nanoklogd  seatd  socklog-unix  turnstiled
```

The kernel's last numbers change with updates; it stays `6.18`. The service list may hold a few more `agetty` lines: those are the text consoles.

## exercise
Find out where the program `sway` lives and which package put it there. Then do the same for the script `level`, which changes the volume. What is different about the second one?

```hint
`command -v NAME` prints where a command is. `xbps-query -o PATH` prints the package that owns a file.
```

```answer
command -v sway
xbps-query -o /usr/bin/sway

The first prints /usr/bin/sway. The second prints the sway package and version, then the path.

command -v level
xbps-query -o ~/.local/bin/level

The first prints /home/you/.local/bin/level. The second prints nothing: no package owns it. It is one of this PC's own scripts, in your home folder, so updates never touch it.
```

## quiz
```quiz
q: Which program starts and watches the services on Void?
a: runit
```

```quiz
q: Which folder holds a link for every service that runs now?
a: /var/service
```

```quiz
q: You want to read the system's logs. Which folder do you look in?
a: /var/log/socklog
```

```quiz
q: Why should you not edit files in /usr/bin by hand?
a: They belong to packages; the next update from xbps replaces them.
```

## mistakes
- Following a guide written for another distribution: its package manager and service commands will not exist here. Look in the Void handbook at [docs.voidlinux.org](https://docs.voidlinux.org/) first.
- Changing a file under `/usr`: the next update quietly undoes it. Put the change in `/etc`, `/usr/local` or your home folder.
- Thinking "rolling" means updates happen by themselves: nothing updates until you run the update command.

## next
Next you see that every setting on this PC is a plain text file you can read and change.
