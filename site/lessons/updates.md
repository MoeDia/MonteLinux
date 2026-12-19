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

Type `update` in a terminal. It is a small function in your `~/.bashrc`. It updates xbps itself, then every installed package: xbps lists what will change and asks `[Y/n]` before it touches anything. Then it cleans up after itself: packages nothing needs any more, kernels older than the running one, and the downloaded files all go. Last, `icons` rebuilds the folder icons in case Papirus changed. Restart when it is done.

Three things to know.

First, xbps updates itself in a transaction of its own, so `update` starts with `xbps-install -Syu xbps` and does the rest after it. `-S` fetches the newest index from the repository, `-u` updates.

Second, the kernel is held on the 6.18 long-term series. The file `/etc/xbps.d/10-kernel.conf` tells xbps to ignore the `linux` and `linux-headers` packages, which would otherwise jump to the next series. The installed kernel package, `linux6.18`, still gets its fixes: 6.18.1, 6.18.2 and so on. After a kernel update, restart, because the old kernel keeps running until you do. The kernel you were running stays on the disk until a later update, as a spare.

Third, settings files you edited in `/etc` are kept. When a package brings a new version of such a file, xbps leaves yours alone and puts the new one beside it, named like `file.new-<version>`; files you never touched are simply replaced. The files this PC changes from the start are listed in `/etc/xbps.d/20-keep.conf`, so no copies appear beside those. If you change another one, `update` names the new copy when it appears: compare the two, then remove the copy.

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
q: Why does update run xbps-install twice?
a: xbps updates itself in a transaction of its own; the second run updates everything else.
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
- Turning the PC off while `update` runs: a package can be left half installed. Let it finish, then restart.
- Removing `/etc/xbps.d/10-kernel.conf` to "get everything": the next update can pull a new kernel series. Leave the file, or read the kernel page at https://docs.voidlinux.org/config/kernel.html first.

## next
Next, see the services that runit starts and keeps running.
