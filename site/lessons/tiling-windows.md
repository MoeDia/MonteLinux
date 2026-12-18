---
id: tiling-windows
title: Windows share the screen
part: system
order: 40
minutes: 12
needs: [six-keys]
---

## idea
On this PC no window floats over another. Sway, the program that places windows, gives each new window a share of the screen. Nothing is hidden behind anything, and no space is wasted.

```term Sway
the program that places every window on the screen and reads every key first
```
```term tiling
placing windows side by side like tiles, with no overlap
```

The first window fills the screen. A second one takes half of it, beside the first. A third makes three equal columns. Between windows there is a gap of 8 pixels.

```term focus
the window that gets your typing; a thin green frame shows it
```

You move the focus with Super and the keys `H`, `J`, `K`, `L`: left, down, up, right, or simply with the mouse: the window under the pointer has the focus. Add `Shift` and the window itself moves that way.

Side by side is not the only shape. `Super+E` turns the current row of windows into a column, one above the other, and back again. `Super+W` stacks them as tabs, one visible at a time. `Super+B` makes the next window split sideways again. `Super+F` makes one window fill the whole screen; press it again to undo.

Small pop-up windows, like the Bluetooth one, float in the middle of the screen instead. `Super+Shift+Space` makes any window float or tile again.

To change sizes, press `Super+Shift+R`. Now `H` and `L` shrink and grow the width, `K` and `J` the height. `Enter` or `Esc` ends it.

## example
Three terminals, then a change of shape:

```keys
Super+Return   one terminal fills the screen
Super+Return   two terminals, side by side
Super+Return   three columns of equal width
Super+E        the three become rows, one above the other
Super+E        back to three columns
```
```output
three terminals that never cover each other; the green frame is on the newest
```

## exercise
Open three terminals. Move the focus to the leftmost one with `Super+H`. Move that window to the far right with `Super+Shift+L` (press it twice). Then make it fill the screen, bring it back, and close all three.

```hint
Follow the green frame: it is the window your keys act on.
```

```answer
Super+H twice puts the frame on the left window. Super+Shift+L twice carries it to the right end. Super+F fills the screen with it; Super+F again puts it back. Super+Shift+Q three times closes all three.
```

## quiz
```quiz
q: What does the green frame mean?
a: That window has the focus: your typing goes to it.
```
```quiz
q: Which chord turns side-by-side windows into a column?
a: Super+E
```
```quiz
q: How do you leave resize mode?
a: Press Enter or Esc.
```

## mistakes
- Typing into the wrong window: look for the green frame before you type.
- Looking for a maximise button: there is none. `Super+F` fills the screen with the focused window.
- Pressing `H` or `L` and seeing nothing typed: you are still in resize mode. Press `Esc`.

## next
Next: more than one screen's worth of windows, on separate desks.
