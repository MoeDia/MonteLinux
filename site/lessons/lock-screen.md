---
id: lock-screen
title: Locking the screen
part: system
order: 120
minutes: 9
needs: [power-and-session]
---

## idea
`Super+Escape` locks the screen. Lock in the power menu does the same. Your programs keep running behind it; only the desktop is hidden until you type your password.

```term lock screen
the screen that hides your desktop until your password is typed
```

The lock program is gtklock. It shows your wallpaper, dimmed, a line in grey, "A cage went in search of a bird.", and a password box shaped like a capsule. It shows no clock, no name and no list of keys, so a passer-by learns nothing from it. Type your password and press `Enter`. A wrong password just clears the box: try again.

```term gtklock
the program that draws the lock screen and checks your password
```

The key runs a small script, `~/.local/bin/lock`. Before it starts gtklock, it starts swayidle, a helper that watches for idle time. While the lock is up, five seconds with no key or mouse turns the monitor off, and the PC's lights with it. A key or a mouse move turns them back on. Left alone again, they go off again after five seconds. When you unlock, the monitor and lights come on and the helper stops.

```term swayidle
a helper that runs a command after a set time with no key or mouse, and another when you come back
```

Nothing on this PC locks or blanks the screen by itself. If you walk away without pressing `Super+Escape`, the desktop stays on and open. Locking is always your choice.

## example
Lock, watch the monitor go dark, and come back.

```keys
Super+Escape     the lock screen: dimmed wallpaper, the line, the password box
(wait 5 s)       the monitor turns off, and the lights with it
Shift            the monitor and lights come back; the lock is still there
(your password)  a mark appears in the box for each character
Enter            the desktop is back, every window as you left it
```
```output
a wrong password: the box empties, the lock stays
the right one: the lock closes
```

## exercise
Open a terminal and type a word at the prompt without pressing `Enter`. Lock the screen, type a wrong password on purpose, then the right one. Check whether the word is still waiting in the terminal. Then find the number 5 in the lock script.

```hint
The script lives in the folder of small programs in your home: `~/.local/bin`.
```

```answer
Super+Return, type: hello (no Enter).
Super+Escape. Type a wrong password and press Enter: the box clears, the lock stays.
Type the right password and press Enter: the desktop returns, and "hello" is still at the prompt, because locking closes nothing.
Then, in the terminal (Ctrl+U clears the word first):
grep -n 5 ~/.local/bin/lock
The swayidle line shows "timeout 5": the monitor goes off after 5 seconds untouched.
```

## quiz
```quiz
q: Which key locks the screen?
a: Super+Escape
```

```quiz
q: Does the screen ever lock by itself on this PC?
a: No. It locks only when you press Super+Escape or choose Lock in the power menu.
```

```quiz
q: What happens after five seconds untouched while the screen is locked?
a: The monitor and the PC's lights turn off; a key or the mouse turns them back on.
```

## mistakes
- Thinking a dark monitor means the PC is off or asleep: it is only the monitor, behind the lock. Press a key.
- Typing the password with Caps Lock on: it is wrong, and the lock does not warn you. Check Caps Lock and type again.
- Walking away without locking because "it will lock soon": it never will. Press `Super+Escape` before you leave.
- Pressing `Super+Escape` again while locked: nothing happens; one lock is enough.

## next
Next, notices: the small boxes that appear at the top right, and how to answer one that asks you something.
