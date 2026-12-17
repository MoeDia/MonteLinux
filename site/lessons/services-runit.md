---
id: services-runit
title: Services start and stop with runit
part: system
order: 450
minutes: 14
needs: [what-void-is]
---

## idea
Some programs have no window. They run in the background from start to shutdown: the network, the clock, Bluetooth, the logs. These are services, and on Void runit looks after them.

```term service
a program that runs in the background, with no window, and is restarted if it stops
```

Each service is a folder in `/etc/sv`, for example `/etc/sv/dhcpcd`. Inside is a small file called `run` that starts the program. A service runs only when its folder is linked into `/var/service`. runit watches that folder: a link appears, the service starts; the link goes, it stops. If the program crashes, runit starts it again.

This PC links these at install: `dbus`, `seatd`, `turnstiled`, `socklog-unix`, `nanoklogd`, `dhcpcd`, `chronyd`, `bluetoothd`, `lights` and `agetty-autologin-tty1`. Void's own default links, such as the other text consoles, may sit beside them; `sv status` shows exactly what is there.

You control a service with `sv`: `sv status`, `sv up`, `sv down`, `sv restart`. System services need `sudo`.

```term sv
runit's command to ask a service how it is, or to start, stop or restart it
```

Some services belong to you, not to the system. turnstile starts them at login and stops them at logout. They live in `~/.config/service`: `dbus` (the session bus), `pipewire` (sound) and `mpd` (music). A fourth folder, `turnstile-ready`, only holds a list of the services that must be up before the login goes on. Yours need no `sudo`: you name them by their path, as in `sv status ~/.config/service/mpd`.

To keep a service linked but stopped at boot, put an empty file named `down` in its folder. The Void handbook explains all of this at https://docs.voidlinux.org/config/services/index.html.

## example
See every system service and how long it has run.

```bash
sudo sv status /var/service/*
```
```output
run: /var/service/bluetoothd: (pid 702) 5410s
run: /var/service/chronyd: (pid 698) 5410s
run: /var/service/dbus: (pid 690) 5410s
run: /var/service/dhcpcd: (pid 701) 5410s
run: /var/service/lights: (pid 715) 5409s
...
```

`run` means it is running; the number after `pid` is its process; the seconds are how long since it last started. A service that keeps restarting shows a small, changing number.

## exercise
Check your own services, then restart mpd and watch its time go back to zero. Use `sv status` on every folder in `~/.config/service`, then `sv restart` on mpd by its path, then `sv status` on it again.

```hint
Your services need no sudo. Name them by path: ~/.config/service/mpd.
```

```answer
sv status ~/.config/service/*
sv restart ~/.config/service/mpd
sv status ~/.config/service/mpd

The first command lists dbus, mpd and pipewire as run, with their seconds.
After the restart, mpd shows a new pid and only a few seconds.
The same works with SVDIR=~/.config/service sv restart mpd.
```

## quiz
```quiz
q: How do you make a system service start at every boot?
a: Link its folder: sudo ln -s /etc/sv/NAME /var/service/
```

```quiz
q: How do you stop a service starting at boot without removing its link?
a: Put an empty file named down in its folder, for example sudo touch /etc/sv/NAME/down.
```

```quiz
q: Which three of your own services start when you log in?
a: dbus (the session bus), pipewire (sound) and mpd (music), from ~/.config/service.
```

## mistakes
- Running `sv status dhcpcd` without `sudo`: it fails with a permission error. System services need `sudo`.
- Running `sudo sv restart mpd`: root looks in `/var/service`, where mpd is not. Your services take your path and no `sudo`.
- Editing a file in `/etc/sv` to change a package's service: an update may replace it. Make a copy under a new name in `/etc/sv` and link that instead.

## next
Next, follow one service, dhcpcd, from the cable to a working network.
