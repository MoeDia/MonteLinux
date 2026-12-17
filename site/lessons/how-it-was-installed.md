---
id: how-it-was-installed
title: How this system was installed
part: system
order: 500
minutes: 13
needs: [the-boot]
---

## idea
This PC was installed from a USB stick holding a Void live system. The stick was made with `void-mklive`, Void's own tool for building live images, with this desktop's files packed inside.

```term live system
a whole Void that runs from the USB stick, without touching the PC's disk
```

On the stick you log in as `root` with the password `voidlinux` and type `installer`. It first checks that the PC started in UEFI mode and that the cable reaches Void's package server. Then it asks four things:

1. your name, in lower case;
2. a computer name, how other devices on the network see this PC;
3. a password, typed twice;
4. the disk to erase, typed, then typed again to confirm. There is no default.

Then it works on its own, in four steps:

1. **Preparing the disk:** everything on it is erased. It gets a 512 MiB EFI partition for GRUB and one ext4 partition, labelled `void`, for the rest.
2. **Installing programs:** every package comes from `repo-default.voidlinux.org`, signed by Void.
3. **Setting up:** the setup step sets the time zone (Asia/Dubai) and language, copies the system's settings into `/etc` and `/usr/local`, turns on auto-login, gives the `wheel` group `sudo`, links the sound files, builds the `lights` program, enables the services, creates your user in its groups and copies your settings into your home. Then it installs GRUB, with its theme.
4. **Finishing:** it unmounts the disk and asks you to remove the stick and press `Enter`.

Everything it prints goes to `/tmp/installer.log` on the stick. If it stops, the last lines there say why.

```term partition
a part of a disk with its own file system
```

## example
See the two partitions the installer made.

```bash
lsblk -f
```
```output
NAME        FSTYPE FSVER LABEL UUID                                 FSAVAIL FSUSE% MOUNTPOINTS
nvme0n1
├─nvme0n1p1 vfat   FAT32 EFI   1A2B-3C4D                             505.2M     1% /boot/efi
└─nvme0n1p2 ext4   1.0   void  5f0e8a1c-...                          850.1G     4% /
```

`EFI` holds GRUB, mounted at `/boot/efi`. `void` holds everything else, mounted at `/`. Your disk name and sizes will differ.

## exercise
Find three traces of the setup step on this PC: the computer name you typed, the time zone, and the groups your user was put in.

```hint
/etc/hostname holds the name; /etc/localtime is a link; id lists your groups.
```

```answer
cat /etc/hostname         # the computer name you typed
ls -l /etc/localtime      # a link to /usr/share/zoneinfo/Asia/Dubai
id                        # groups include wheel, audio, video, input, _seatd,
                          # _pipewire, bluetooth and socklog
```

## quiz
```quiz
q: Why does the installer ask for the disk twice?
a: Everything on it is erased, so a typing mistake must not pick the wrong disk.
```

```quiz
q: Where do the installed packages come from?
a: Void's official, signed repository, repo-default.voidlinux.org.
```

```quiz
q: The installer stopped with an error. Where do you look?
a: /tmp/installer.log on the running stick: its last lines say what failed.
```

## mistakes
- Leaving the stick in at the restart: the PC may boot the live system again. Remove it, then press `Enter`.
- Starting the installer without the cable: it stops with "no network". Plug the cable in first.
- Reading `/tmp/installer.log` after the restart: it lived on the stick and is gone. Read it before you restart.

## next
Next, put the pieces into a routine that keeps this PC healthy.
