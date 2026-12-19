---
id: system-review
title: The whole system, once more
part: system
order: 530
minutes: 15
needs: [keeping-it-healthy, how-it-was-installed]
---

## idea
You now know the pieces of this PC. This lesson joins them into one map: a key you press, the program it starts, and the plain file that decides how it behaves.

```term review
using what you learnt again, so it stays
```

Almost every key lives in one file, `~/.config/sway/config`. Each `bindsym` line names a key and what it runs. Many of them run a small script in `~/.local/bin`, and each script uses one program:

```text
key              program               settings or script
Super+Return     foot                  ~/.config/foot/foot.ini
Super+D          rofi                  ~/.config/rofi/
Super+C          rofi-calc             ~/.config/rofi/calc.rasi
Super+V          cliphist, rofi        ~/.local/bin/clipboard
Super+S          grim, slurp, satty    ~/.local/bin/shot
Super+R          wf-recorder           ~/.local/bin/record
Super+Escape     gtklock, swayidle     ~/.local/bin/lock
Super+Shift+E    rofi, zzz             ~/.local/bin/power
Super+/          rofi                  ~/.local/bin/keys
Super+- / =      wpctl, eww            ~/.local/bin/level
Super+Shift+- /= ddcutil, eww          ~/.local/bin/level
Super+[ ] \      mpc, playerctl        ~/.local/bin/media
Super+Shift+B    bluetui               ~/.local/bin/popup
Super+M          wiremix               ~/.local/bin/popup
Super+T          rTorrent, rofi, fzf   ~/.local/bin/torrent
```

Under the keys sits the system. runit starts the services linked in `/var/service`, and turnstile starts yours from `~/.config/service`. xbps installs and updates every package, when you type `update`. socklog keeps the logs in `/var/log/socklog/`. Your settings are plain files in your home; the system's are in `/etc` and `/usr/local`, where updates do not overwrite them.

When something misbehaves, walk the map backwards: the key, the line in the Sway config, the script, the program, its settings file, and last the service or the logs.

## example
Let the key-help sheet confirm one row of the map.

```keys
Super+/          the key list opens, read from the Sway config
type: record     the list narrows to the recording key
Esc              the list closes
```
```output
Super+r                exec $bin/record toggle
```

`$bin` is `~/.local/bin`, so the key runs `~/.local/bin/record`, which runs wf-recorder.

## exercise
Pick `Super+Shift+B` and `Super+0`. For each, find its line in the Sway config, the script or program it runs, and one more place it touches: a settings file, a service or a log.

```hint
grep -n 'Shift+b\|+0 ' ~/.config/sway/config
```

```answer
grep -n 'Shift+b\|+0 ' ~/.config/sway/config
  Super+Shift+B: exec ~/.local/bin/popup bluetooth bluetui --ascii
      bluetui talks to the bluetoothd system service: sudo sv status bluetoothd
  Super+0: exec $bin/level volume mute
      ~/.local/bin/level runs wpctl, which talks to PipeWire,
      your own service: sv status ~/.config/service/pipewire
```

## quiz
```quiz
q: Which file holds almost every key?
a: ~/.config/sway/config, one bindsym line per key.
```

```quiz
q: Where do the system services live, and where do yours?
a: System: /etc/sv, enabled by links in /var/service. Yours: ~/.config/service, started by turnstile at login.
```

```quiz
q: The sound stopped. Name two checks, in order.
a: sv status ~/.config/service/pipewire, then wpctl status to see the outputs.
```

```quiz
q: Which command updates the whole PC?
a: update, which runs sudo xbps-install -Su and then icons.
```

## mistakes
- Fixing the program first when a key does nothing: the key's line may be wrong. Start at the Sway config.
- Editing a file under `/usr/share` to change a setting: an update replaces it. Put your change in your home or in `/etc`.
- Skipping the quiz because the lessons felt easy: recalling is what makes it stay.

## next
Next, the programming part begins, and the terminal you know becomes your workbench.
