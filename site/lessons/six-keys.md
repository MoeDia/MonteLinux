---
id: six-keys
title: Six keys that carry you a long way
part: system
order: 30
minutes: 10
needs: [login-and-screen]
---

## idea
Super is the key with a logo on it, between `Ctrl` and `Alt` on the left. Held down with another key, it gives an order to the desktop.

```term chord
keys held down together, written with a + between them, like Super+D
```

Six chords open most of what you need on the first day:

- `Super+D` opens the launcher. Type a few letters of a program's name, then `Enter`.
- `Super+Return` opens a terminal.
- `Super+/` lists every key. Type a word and the list narrows.
- `Super+Shift+Q` closes the window you are in.
- `Super+Escape` locks the screen.
- `Super+Shift+E` opens the power menu: lock, sleep, restart, power off.

```term launcher
a box where you type a few letters of a program's name to start it
```

Some chords open a window. A window stays until you close it with `Super+Shift+Q`. Others open a menu over everything for a moment. `Esc` closes a menu, and so does the chord that opened it or `Super+Shift+Q`. Its frame is green while it is in front, and the windows behind go grey.

```term menu
a short list over the windows; arrows or letters pick a row, Enter does it, Esc closes it
```

The key list is read straight from the desktop's own settings. So it is never out of date: if a key is not in it, the key does nothing.

## example
Start the file manager without the mouse:

```keys
Super+D        the launcher opens, its field empty and waiting
thu            the list narrows to Thunar, the file manager
Enter          Thunar opens on your home folder
Super+Shift+Q  Thunar closes again
```
```output
a file window, open and then closed, in five key presses
```

## exercise
Press each of the six chords once and look at what opens. Close a menu with `Esc` and a window with `Super+Shift+Q`. Do not press `Enter` in the power menu. Then open the key list with `Super+/` and type `lock`. Which keys are left?

```hint
On the lock screen, type your password and press Enter to come back.
```

```answer
Windows: Super+Return (terminal); Super+D, Super+/ and Super+Shift+E open menus that Esc closes; Super+Escape locks (your password brings you back); Super+Shift+Q closes the window you are in. Typing lock in the key list leaves one line: Super+Escape, which runs the lock.
```

## quiz
```quiz
q: Which chord opens the launcher?
a: Super+D
```
```quiz
q: Which chord closes the window you are in?
a: Super+Shift+Q
```
```quiz
q: You forgot a key. Which chord lists them all?
a: Super+/
```

## mistakes
- Pressing the letter first, then Super: nothing happens. Hold Super down first, then tap the letter.
- Pressing `Esc` on a window: it stays. A window closes with `Super+Shift+Q`.
- Pressing `Enter` in the power menu just to look: the first row is Lock, so the screen locks. Use `Esc` to leave it.

## next
Next: what happens on the screen when several windows are open at once.
