---
id: usb-drives
title: USB drives, from plug to eject
part: system
order: 320
minutes: 11
needs: [opening-files]
---

## idea
When you plug in a USB stick or disk, a small program called udiskie opens it for you, and its name appears in the bar, at the right. When you are done, you eject it before you pull it out.

```term mount
to attach a drive's files to a folder, so programs can read and write them there
```

```term eject
to finish every write, detach the drive's files from their folder and power the drive down, so it is safe to pull out
```

udiskie starts with the desktop, from the script `~/.local/bin/session`, with two options: `--no-tray` (no small icon) and `--no-notify` (no notices: the bar shows the drive instead). It mounts each drive in a new folder under `/run/media/` and your user name, named after the drive's label:

```text
/run/media/you/STICK
```

Click the drive's name in the bar and a small panel opens: how much room is left, **Open** and **Eject**. Open shows the folder in Thunar. Eject finishes every write, switches the drive off, and a notice says you can pull it out. If a file on it is still open, the notice says so and nothing is lost: close it and eject again. With more than one drive in, the bar says how many, and the panel lists them all.

Writing to a USB drive is not instant. The PC may still be copying in the background after Thunar says it is done. That is why you eject first: the eject command waits until every byte is written, and only then returns.

The terminal can do the same, with `udiskie-umount` and the folder:

- `udiskie-umount -d /run/media/you/STICK` unmounts the drive and powers it down. When the command returns, pull it out.
- `udiskie-umount -a` unmounts every drive udiskie handles.

`lsblk` lists every disk and where it is mounted. Run it before and after, and you see the drive come and go.

To move files between this PC and a phone, you need no stick. **LocalSend** sends them over your home network. Start it from the launcher and open LocalSend on the phone too. On the sending side, choose Send, pick the files, then the other device. On the receiving side, accept. Files sent to this PC land in `~/Downloads`. It receives only while its window is open.

## example
Plug in a USB stick, look at it, and eject it.

```bash
lsblk -o NAME,SIZE,LABEL,MOUNTPOINTS
udiskie-umount -d /run/media/$USER/STICK
lsblk -o NAME,SIZE,LABEL,MOUNTPOINTS
```

```output
NAME          SIZE LABEL MOUNTPOINTS
sda          14.9G
└─sda1       14.9G STICK /run/media/you/STICK
nvme0n1     931.5G
├─nvme0n1p1   512M EFI   /boot/efi
└─nvme0n1p2   931G void  /
NAME          SIZE LABEL MOUNTPOINTS
nvme0n1     931.5G
├─nvme0n1p1   512M EFI   /boot/efi
└─nvme0n1p2   931G void  /
```

Your stick's label and sizes will differ: use your own label in place of `STICK`. After `-d`, the stick is gone from the list.

## exercise
Plug in a USB stick. Copy one picture onto it with Thunar. Then eject it safely from the terminal, and check that it is no longer mounted before you pull it out.

```hint
The stick's name is in the bar. `$USER` stands for your user name in a command.
```

```answer
Plug it in: its name appears in the bar. Click it, then Open. Copy a picture into the folder.

In the terminal:

udiskie-umount -d /run/media/$USER/STICK
lsblk -o NAME,MOUNTPOINTS

The stick is gone from the list. Now pull it out.
```

## quiz
```quiz
q: Under which folder does udiskie mount a USB drive?
a: /run/media/ and your user name, then the drive's label.
```

```quiz
q: Which command unmounts a drive and powers it down?
a: udiskie-umount -d FOLDER
```

```quiz
q: Where on the screen do you eject a drive?
a: Click its name in the bar, then Eject.
```

```quiz
q: Why eject before pulling the drive out, even when copying looks finished?
a: Writes may still be going on; ejecting waits until they are done.
```

## mistakes
- Pulling the stick out right after copying: the last writes can be lost and the files broken. Eject first, then pull.
- Ejecting while a terminal or Thunar is still inside the drive's folder: the drive is busy and stays mounted. Leave the folder, then eject again.
- Opening LocalSend on the phone only: each device finds the other only while LocalSend is open on both, on the same network.
- Looking for the drive in `~` or `/mnt`: udiskie puts it under `/run/media/`. Click its name in the bar, or run `lsblk`.

## next
Next you learn Firefox without the mouse.
