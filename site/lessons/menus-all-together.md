---
id: menus-all-together
title: One kind of menu
part: system
order: 100
minutes: 9
needs: [menus]
---

## idea
Every menu on this PC is the same program: rofi. The launcher, the calculator, the clipboard history, the power menu, the timer, the wallpaper picker and the key list are all rofi lists. So are two menus that open by themselves: the action picker of a notice, and the picker that asks which screen to share. Each one looks the same, a square box in the middle of the screen, and each one takes the same keys.

```term rofi
the program that draws every menu on this PC: a list you narrow by typing and pick from with Enter
```

The keys are few. Type a few letters and the list narrows to the rows that match. `Up` and `Down` move the green row. `Enter` does what the green row says. `Esc` closes the menu and changes nothing.

```term narrow
type letters so that only the rows containing them stay in the list
```

The green text marks the row that `Enter` will act on. Green means "here" everywhere on this desktop, so the chosen row is never grey and never boxed.

A short menu, like the power menu with four rows, is quicker with the arrows. A long one, like the key list or the clipboard, is quicker to narrow: type `lock`, and only the rows about locking stay.

Learn this once, and every menu you meet later is already known. If a menu opened by mistake, `Esc` is always the way out.

## example
Open three menus, one after another, with the same keys.

```keys
Super+/          the key list opens: every key in the Sway config
lock             the list narrows to the lines about locking
Esc              the list closes, nothing done
Super+Shift+E    the power menu: Lock, Sleep, Restart, Power off
Down             the green row moves to Sleep
Esc              the menu closes, nothing done
Super+V          the clipboard history: your latest copies, newest first
Esc              closed, the clipboard is unchanged
```
```output
Super+Escape           exec $bin/lock
```

That last line is what the key list shows after you type `lock`: the key on the left, what it runs on the right.

## exercise
Open the launcher with `Super+D`. Without touching the mouse, find the entry called Timer by narrowing, but do not start it: close the launcher instead. Then open the key list and find which key opens Bluetooth.

```hint
In the key list, type a part of the word that the command line contains.
```

```answer
Super+D, type "tim": the list narrows to Timer, in green. Press Esc: the launcher closes and no timer starts.
Super+/, type "blue": the line reads
Super+Shift+b          exec $bin/popup bluetooth bluetui --ascii
So Super+Shift+B opens Bluetooth. Press Esc to close the list.
```

## quiz
```quiz
q: Which key leaves any menu with nothing changed?
a: Esc
```

```quiz
q: What is the quickest way through a long list, like the clipboard or the key list?
a: Type a few letters so the list narrows, then press Enter.
```

```quiz
q: What does the green text in a menu mean?
a: That row is the one Enter will act on: green marks "here".
```

## mistakes
- Pressing `Enter` just to look at a row: `Enter` does the row's action. Move with `Up` and `Down` to look, and press `Enter` only to choose.
- Scrolling a long list with the mouse: it is slow. Type a few letters to narrow it.
- Clicking outside a menu and expecting it to stay: rofi may close. Open it again with its key.
- Hunting through menus for a key you forgot: open `Super+/` and type a word from what the key does.

## next
Next, the power menu up close: four ways to leave the desktop, and which ones keep your work.
