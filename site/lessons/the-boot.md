---
id: the-boot
title: The boot, from GRUB to the desktop
part: system
order: 490
minutes: 14
needs: [services-runit]
---

## idea
From the power button to the desktop, each step starts the next. Knowing the chain tells you where to look when one link breaks.

1. **The firmware** (UEFI) finds GRUB on the small EFI partition.
2. **GRUB** waits 1 second, hidden. Hold `Shift`, or press `Esc` or `F4`, and its menu appears, black with a green chosen line. Otherwise it starts the kernel.
3. **The kernel**, `linux6.18`, starts with the options `quiet loglevel=3 console=tty3 vt.global_cursor_default=0 mitigations=off split_lock_detect=off nowatchdog nmi_watchdog=0 preempt=full`: few messages, and those on screen 3, which you never see, no blinking cursor, the CPU's security slowdowns off for speed, no slowing of games that do split locks, no watchdog timers, and the kernel ready to pause any work for your input.
4. **The initramfs**, made by dracut for this PC's hardware only, finds the disk and hands over.
5. **runit, stage 1** (`/etc/runit/1`) runs the scripts in `/etc/runit/core-services` once: they load drivers, mount the disks and set the computer name. `ls /etc/runit/core-services` lists them. One of them, `90-cpu-performance.sh`, tells every Ryzen core to prefer speed over saving power; `95-trim.sh` tells the SSD which blocks are free, in the background.
6. **runit, stage 2** starts every service linked in `/var/service`.
7. **agetty-autologin-tty1** logs you in on the first console, with no password: the lock screen asks for it at the end.
8. **bash** reads `~/.bash_profile`, which starts Sway on tty1. Sway's messages go to `~/.local/state/sway.log`.
9. **Sway** reads `~/.config/sway/config`: it sets the screen to 144 Hz and runs `~/.local/bin/lock start`. Once the lock covers the screen, `~/.local/bin/session` starts the rest behind it: the bar, the clipboard history, udiskie and the wallpaper. If the screen cannot be locked, the desktop closes again.

```term kernel
the core of the system: it runs programs and talks to the hardware
```

```term initramfs
a small file system loaded with the kernel, holding just enough to reach the real disk
```

At the same time, turnstile starts your own services from `~/.config/service`: the session bus, PipeWire and mpd.

GRUB's settings live in `/etc/default/grub`. After you change that file, run `sudo update-grub`, or the change does nothing.

## example
See which kernel started, and with which options.

```bash
uname -r
cat /proc/cmdline
```
```output
6.18.8_1
BOOT_IMAGE=/boot/vmlinuz-6.18.8_1 root=UUID=5f0e... ro quiet loglevel=3 mitigations=off split_lock_detect=off nowatchdog nmi_watchdog=0 preempt=full
```

The options at the end are the ones set in `/etc/default/grub` on the line `GRUB_CMDLINE_LINUX_DEFAULT`. Your version and UUID will differ.

## exercise
Find the evidence for three links of the chain on this PC: the CPU setting from stage 1, the autologin service from stage 2, and the last lines Sway wrote at login.

```hint
The CPU setting is a file under /sys/devices/system/cpu/cpu0/cpufreq/.
```

```answer
cat /sys/devices/system/cpu/cpu0/cpufreq/energy_performance_preference
                                      # performance (set by 90-cpu-performance.sh)
sudo sv status agetty-autologin-tty1  # run: agetty-autologin-tty1: (pid ...) ...s
tail ~/.local/state/sway.log          # Sway's last messages from this login
```

## quiz
```quiz
q: The PC starts but you need GRUB's menu. What do you do?
a: Hold Shift, or press Esc or F4, while GRUB waits its 1 second.
```

```quiz
q: Which runit stage starts the services in /var/service?
a: Stage 2. Stage 1 runs the core-services scripts once before it.
```

```quiz
q: You edited /etc/default/grub and nothing changed at the next boot. What was missed?
a: sudo update-grub, which writes the edit into GRUB's real configuration.
```

## mistakes
- Pressing a key once text or the desktop appears: GRUB's second has passed. Hold `Shift` from the moment you press the power button.
- Looking for Sway's errors in the system logs: Sway writes to `~/.local/state/sway.log`.
- Removing `quiet` to "see more" and forgetting `sudo update-grub`: nothing changes. Run it after every edit of `/etc/default/grub`.

## next
Next, see how the installer put all of this on the disk in the first place.
