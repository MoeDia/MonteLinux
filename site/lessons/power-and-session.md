---
id: power-and-session
title: Ways to leave the desktop
part: system
order: 110
minutes: 10
needs: [menus]
---

## idea
`Super+Shift+E` opens the power menu. It has four rows: Lock, Sleep, Restart and Power off.

```term session
everything running since you logged in: Sway, the bar, and every window you opened
```

Lock and Sleep keep your session. Lock hides the desktop behind a password; your programs keep running. Sleep puts the whole PC into a low-power state; a key or the power button brings it back with every window as it was.

```term sleep
the PC nearly off, its work held in memory, back in seconds
```

Restart and Power off end the session. They close every program at once and do not ask you to save first. Save your work before you choose them.

The menu is a small script, `~/.local/bin/power`. Sleep, Restart and Power off are system jobs that normally need your password. One file, `/etc/sudoers.d/20-power`, allows exactly three commands without a password for your group: `zzz` (sleep), `reboot` and `poweroff`. Nothing else is allowed that way.

There is a fifth way out, with no row: `swaymsg exit` in a terminal ends Sway. You land on the text screen, tty1. On this PC tty1 logs you in by itself, and your login starts Sway again, so a fresh desktop appears a moment later, behind the lock screen. It is a quick way to restart the session without restarting the PC.

A last key is not a way out at all. `Super+Shift+C` reloads the Sway config: Sway reads its settings again and keeps every window open.

## example
Open the power menu, look, and leave without doing anything.

```keys
Super+Shift+E    the power menu opens in the middle of the screen
Down             the green row moves from Lock to Sleep
Esc              the menu closes; nothing happened
```
```output
Lock
Sleep
Restart
Power off
```

Now read the one rule that lets the menu work without a password. Only root may read the file, so `sudo` asks for your password first:

```bash
sudo cat /etc/sudoers.d/20-power
```
```output
[sudo] password for <your name>:
# power menu: these three, for wheel, without a password. Nothing else.
%wheel ALL=(root) NOPASSWD: /usr/bin/zzz, /usr/bin/reboot, /usr/bin/poweroff
```

## exercise
You have a terminal and Firefox open. Restart only the session, not the PC, and check afterwards that the desktop came back by itself.

```hint
The fifth way has no row in the menu. It is a command for Sway.
```

```answer
In a terminal (Super+Return), type:
swaymsg exit
The windows close and the text screen shows for a moment. Auto-login on tty1 logs you in, and the login starts Sway again, locked. Type your password: the bar and an empty workspace 1 come back. Firefox and the terminal are gone; open them again if you need them.
```

## quiz
```quiz
q: Which two rows of the power menu keep your open windows?
a: Lock and Sleep.
```

```quiz
q: Which file lets the menu sleep, restart and power off without your password?
a: /etc/sudoers.d/20-power
```

```quiz
q: What does Super+Shift+C do to your open windows?
a: Nothing: it only reloads the Sway config, and every window stays.
```

## mistakes
- Choosing Restart or Power off with unsaved work: everything closes at once, with no question. Save first.
- Holding the power button to turn the PC off: that cuts it like pulling the plug. Use Power off in the menu.
- Typing `swaymsg exit` and expecting to pick a user: auto-login starts your own desktop again, and the lock screen asks for your password.
- Expecting the rule to cover other commands, like `sudo xbps-install`: it names only `zzz`, `reboot` and `poweroff`. Everything else through `sudo` still asks for your password.

## next
Next, Lock up close: what the lock screen shows, and what happens to the monitor while you are away.
