---
id: workspaces
title: Several desks, one screen
part: system
order: 50
minutes: 10
needs: [tiling-windows]
---

## idea
One screen fills up fast. So you have several desks, and the screen shows one at a time. The others wait exactly as you left them.

```term workspace
a desk: a full screen of its own for one kind of work; Sway calls it a workspace
```

`Super+1` to `Super+9` go to a desk. `Super+Shift+1` to `Super+Shift+9` send the focused window to a desk, and you stay where you are.

```term send
move the focused window to another desk without going there yourself
```

The left end of the bar shows your desks by number. Desks 1, 2 and 3 are always shown. A higher desk shows only while it holds a window.

- A dim grey number is an empty desk.
- A brighter grey number is a desk with windows on it.
- The number between green brackets, like `[1]`, is the desk you are on now.
- A red number means a window there wants your attention.

You can click a number to go to that desk.

Give each kind of work the same desk every day, for example 1 the browser, 2 terminals, 3 games. Steam games always open on desk 3 by themselves. Your hands soon know the way.

## example
A terminal on desk 2, the file manager on desk 1:

```keys
Super+2        desk 2: empty; the green brackets move to the 2
Super+Return   a terminal fills desk 2
Super+1        desk 1; the 2 is now brighter grey: it holds a window
Super+D        the launcher; type thu and press Enter for Thunar
Super+2        back to the terminal, untouched
```
```output
two desks with one window each; the bar shows which desk you are on
```

## exercise
You are on desk 2 with one terminal. Predict first: you press `Super+Shift+3`. Where are you, and where is the terminal? Write your guess down, then try it. Bring the terminal back to desk 2 and close it.

```hint
Sending moves the window, not you.
```

```answer
You stay on desk 2, now empty. The terminal waits on desk 3, whose number turns brighter grey. To bring it back: Super+3, then Super+Shift+2, then Super+2, then Super+Shift+Q.
```

## quiz
```quiz
q: Which chord sends the focused window to desk 4?
a: Super+Shift+4
```
```quiz
q: In the bar, what do the green brackets around a number mean?
a: The desk you are on now.
```
```quiz
q: Which desk do games from Steam open on?
a: Desk 3.
```

## mistakes
- Pressing `Super+Shift+2` and expecting to follow the window: you stay. Press `Super+2` to go after it.
- A window seems gone: look at the bar for a brighter grey number, and visit that desk.
- Looking for desk 5 in the bar while it is empty: higher desks show only while they hold a window. `Super+5` still takes you there.

## next
Next: the bar itself, read from left to right.
