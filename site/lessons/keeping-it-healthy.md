---
id: keeping-it-healthy
title: A short routine keeps it healthy
part: system
order: 510
minutes: 14
needs: [updates, services-runit]
---

## idea
This PC needs little care, but it needs some, and only when you choose. A short routine, once every few weeks, catches problems while they are small.

```term routine
the same short list of checks, done in the same order each time
```

1. **Update.** `update`, run a second time if xbps updated itself. Restart if a kernel came.
2. **Old kernels.** Each kernel update leaves the one before on the disk. `vkpurge list` shows the old ones; `man vkpurge` shows how to remove them. Always keep the one `uname -r` names.
3. **Leftover packages.** `sudo xbps-remove -o` removes packages that were pulled in for something you have since removed. `sudo xbps-remove -O` empties old downloads from the package cache. Both list what they will do and ask first.
4. **Services.** `sudo sv status /var/service/*`. Every line should start with `run:` and show a large number of seconds. A small, changing number means a service keeps crashing.
5. **Logs.** The `socklog` services keep the system's messages in `/var/log/socklog/`, one folder per kind. Your user is in the `socklog` group, so you can read them. `svlogtail` shows the latest; `less /var/log/socklog/everything/current` lets you scroll. Look for the words `error` and `fail`.
6. **Space.** `df -h /` shows how full the disk is. `du -sh ~/* | sort -h` shows which folder in your home grew.
7. **Package check.** `sudo xbps-pkgdb -a` checks every installed package: files present and unchanged, dependencies met. It reports what it finds wrong; a quiet run is a good sign.

```term orphan
a package installed only as a dependency of another, which nothing needs any more
```

```term cache
a folder of downloaded packages that xbps keeps after installing them
```

## example
See how full the disk is.

```bash
df -h /
```
```output
Filesystem      Size  Used Avail Use% Mounted on
/dev/nvme0n1p2  915G   38G  831G   5% /
```

`Avail` is the space left. Look again when `Use%` passes 80.

## exercise
Run steps 3 to 7 of the routine. For step 3, read what each command would remove, then answer `n` unless you are sure. In the logs, find the most recent line that contains `error`.

```hint
grep -i error /var/log/socklog/everything/current | tail -n 1
```

```answer
sudo xbps-remove -o          # lists orphans and asks; n to leave them
sudo xbps-remove -O          # lists old cached packages and asks
sudo sv status /var/service/*
grep -i error /var/log/socklog/everything/current | tail -n 1
df -h /
du -sh ~/* | sort -h         # the biggest folders last
sudo xbps-pkgdb -a           # quiet: every package checks out
```

## quiz
```quiz
q: Which command removes packages nothing needs any more?
a: sudo xbps-remove -o
```

```quiz
q: In sv status, what does a small number of seconds that keeps changing mean?
a: The service keeps stopping and runit keeps restarting it: look at its logs.
```

```quiz
q: Where does socklog keep the system's messages?
a: In folders under /var/log/socklog/, for example /var/log/socklog/everything/current.
```

## mistakes
- Answering `Y` to `xbps-remove -o` without reading: a program you use may be on the list. Read it, answer `n`, and mark the one you want with `sudo xbps-pkgdb -m manual NAME`.
- Removing kernels with vkpurge before reading `man vkpurge`: check `uname -r` first and keep that kernel.
- Reading the logs only after something breaks: a quick look in the routine shows the first warnings.

## next
Next, see which doors this PC has open to the network, and who may use `sudo`.
