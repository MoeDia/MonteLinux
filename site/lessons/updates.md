---
id: updates
title: Updates happen when you ask
part: system
order: 440
minutes: 12
needs: [what-void-is]
---

## idea
Every program on this PC came as a package from Void's official repositories. The package manager, xbps, fetches packages, installs them and updates them. Nothing updates on its own: an update runs only when you start one.

```term package
one program's files, with its name and version, as Void builds and signs them
```

```term repository
a server that holds Void's packages and an index of what is in them
```

Type `update` in a terminal. It is a small function in your `~/.bashrc`: it runs `sudo xbps-install -Su`, then `icons`, which rebuilds the folder icons in case Papirus changed. `-S` fetches the newest index from the repository, `-u` updates every installed package. xbps lists what will change and asks `[Y/n]` before it touches anything.

Three things to know.

First, xbps updates itself in a transaction of its own. If a new xbps is out, that is all the first run does. Run `update` once more for the rest.

Second, the kernel is held on the 6.18 long-term series. The file `/etc/xbps.d/10-kernel.conf` tells xbps to ignore the `linux` and `linux-headers` packages, which would otherwise jump to the next series. The installed kernel package, `linux6.18`, still gets its fixes: 6.18.1, 6.18.2 and so on. After a kernel update, restart, because the old kernel keeps running until you do.

Third, settings files you edited in `/etc` are kept. When a package brings a new version of such a file, xbps leaves yours alone and puts the new one beside it, named like `file.new-<version>`; files you never touched are simply replaced. `man xbps.d`, under `keepconf`, shows how to keep even those.

## example
Ask what an update would do, without doing it. `-n` is a dry run.

```bash
sudo xbps-install -Sun
```
```output
[*] Updating repository `https://repo-default.voidlinux.org/current/x86_64-repodata' ...
firefox-146.0_1 update x86_64 https://repo-default.voidlinux.org/current
mesa-dri-25.3.2_1 update x86_64 https://repo-default.voidlinux.org/current
linux6.18-6.18.9_1 update x86_64 https://repo-default.voidlinux.org/current
```

Each line names a package with its new version and the word `update`; your version of xbps may add columns, such as sizes. Your list will differ, and is empty when nothing is newer. Nothing was changed.

## exercise
Find out whether a kernel update is waiting, and which kernel is running now. Use the dry run above, then two more commands: `uname -r` prints the running kernel, and `xbps-query -p pkgver linux6.18` prints the installed kernel package's version.

```hint
If the installed version and the running one differ, a kernel was updated and the PC has not restarted since.
```

```answer
sudo xbps-install -Sun | grep linux6.18   # a line here means a newer kernel is waiting
uname -r                                  # e.g. 6.18.8_1, the kernel running now
xbps-query -p pkgver linux6.18            # e.g. linux6.18-6.18.8_1, the one installed

If uname -r and the installed version match, you are running the newest installed kernel.
If they differ, restart. If the dry run lists linux6.18, run update, then restart.
```

## quiz
```quiz
q: You ran update and it only updated xbps. What now?
a: Run update again: xbps updates itself in a transaction of its own, and the second run does the rest.
```

```quiz
q: Why does an update never move this PC to the next kernel series?
a: /etc/xbps.d/10-kernel.conf has ignorepkg=linux and ignorepkg=linux-headers, so only linux6.18 is updated, within 6.18.
```

```quiz
q: A kernel update finished. Is the new kernel running?
a: No. It runs after a restart; uname -r shows the running one.
```

## mistakes
- Answering `Y` without reading the list: you miss a kernel update or a large download. Read the lines, then answer.
- Stopping after the first run when it only updated xbps: the rest stays old. Run `update` a second time.
- Removing `/etc/xbps.d/10-kernel.conf` to "get everything": the next update can pull a new kernel series. Leave the file, or read the kernel page at https://docs.voidlinux.org/config/kernel.html first.

## next
Next, see the services that runit starts and keeps running.
