---
id: lock-screen
title: Locking the screen
part: system
order: 120
minutes: 9
needs: [power-and-session]
---

## idea
The PC starts locked. Later, `Super+Escape` locks the screen, and Lock in the power menu does the same. Your programs keep running behind it; only the desktop is hidden until you type your password.

```term lock screen
the screen that hides your desktop until your password is typed
```

The lock program is gtklock. It shows your wallpaper and a plain square-cornered password box. It shows no clock, no name and no list of keys, so a passer-by learns nothing from it. Type your password and press `Enter`. A wrong password just clears the box: try again.

```term gtklock
the program that draws the lock screen and checks your password
```

The key runs a small script, `~/.local/bin/lock`. Before it starts gtklock, it starts swayidle, a helper that watches for idle time. Eight seconds after you lock, the monitor turns off, and the PC's lights with it. A key or a mouse move turns them back on. From then on they wait 30 seconds without a key or the mouse before they go off again, so you have time to type. When you unlock, the monitor and lights come on and the helper stops.

```term swayidle
a helper that runs a command after a set time with no key or mouse, and another when you come back
```

Once you are in, nothing on this PC locks or blanks the screen by itself. If you walk away without pressing `Super+Escape`, the desktop stays on and open. Locking is always your choice.

## example
Lock, watch the monitor go dark, and come back.

```keys
Super+Escape     the lock screen: your wallpaper and the password box
(wait 8 s)       the monitor turns off, and the lights with it
Shift            the monitor and lights come back; the lock is still there
(your password)  a mark appears in the box for each character
Enter            the desktop is back, every window as you left it
```
```output
a wrong password: the box empties, the lock stays
the right one: the lock closes
```

## exercise
Open a terminal and type a word at the prompt without pressing `Enter`. Lock the screen, type a wrong password on purpose, then the right one. Check whether the word is still waiting in the terminal. Then find the two waiting times in the lock script.

```hint
The script lives in the folder of small programs in your home: `~/.local/bin`.
```

```answer
Super+Return, type: hello (no Enter).
Super+Escape. Type a wrong password and press Enter: the box clears, the lock stays.
Type the right password and press Enter: the desktop returns, and "hello" is still at the prompt, because locking closes nothing.
Then, in the terminal (Ctrl+U clears the word first):
grep -n 'for after' ~/.local/bin/lock
The line reads "for after in $first 30". first is 8: 8 seconds after locking, then 30 seconds once you have woken it. (When the PC has just started, first is 30 too.)
```

## quiz
```quiz
q: Which key locks the screen?
a: Super+Escape
```

```quiz
q: Does the screen ever lock by itself on this PC?
a: Only when the PC starts. After that it locks when you press Super+Escape or choose Lock in the power menu.
```

```quiz
q: What happens eight seconds after you lock the screen?
a: The monitor and the PC's lights turn off; a key or the mouse turns them back on.
```

## mistakes
- Trusting the lock to protect the disk: it guards the running desktop. Someone who takes the PC, or starts it from a USB stick, can read the files, because the disk is not encrypted.
- Thinking a dark monitor means the PC is off or asleep: it is only the monitor, behind the lock. Press a key.
- Typing the password with Caps Lock on: it is wrong, and the lock does not warn you. Check Caps Lock and type again.
- Walking away without locking because "it will lock soon": it never will. Press `Super+Escape` before you leave.
- Pressing `Super+Escape` again while locked: nothing happens; one lock is enough.

## next
Next, notices: the small boxes that appear at the top right, and how to answer one that asks you something.
