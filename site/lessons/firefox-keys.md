---
id: firefox-keys
title: Firefox without the mouse
part: system
order: 330
minutes: 12
needs: [six-keys]
---

## idea
Firefox is the only browser on this PC. It has no key of its own on the desktop: press `Super+D`, type `fire` and press `Enter`.

```term browser tab
one page inside a browser window, shown in the strip at the top; nothing to do with the Tab key
```

```term address bar
the box at the top of the window that shows the page's address; you type a new address or a search there
```

A handful of keys do most of the work. `Ctrl+T` opens a new tab with the cursor already in the address bar. `Ctrl+W` closes the tab in front. `Ctrl+Shift+T` brings back the last tab you closed; press it again for the one before. `Ctrl+L` jumps to the address bar and selects the whole address, so you can type over it. `Ctrl+Tab` goes to the next tab, `Ctrl+Shift+Tab` to the one before.

Tabs are also numbered from the left. `Alt+1` to `Alt+8` go straight to that tab. `Alt+9` goes to the last tab, however many there are.

Two keys close more than a tab. `Super+Shift+Q` is the desktop's key for closing a window: on Firefox it closes the whole window with every tab in it. If that happens, open Firefox again and press `Ctrl+Shift+N`: it brings back the closed window, tabs and all.

New tabs and the start page are empty on purpose: a blank page, no news, no sponsored tiles. The cursor waits in the address bar.

## example
Open a tab, close it by mistake, and bring it back.

```keys
Super+D, fire, Enter       Firefox opens a window
Ctrl+T                     a new tab, the cursor in its address bar
voidlinux.org, Enter       Void's home page in that tab
Ctrl+W                     the tab is gone
Ctrl+Shift+T               the tab is back, on the same page
```
```output
the tab strip shows one tab again, with Void's page title in it
```

## exercise
Open Firefox. Load `voidlinux.org` in the first tab and `docs.voidlinux.org` in a second tab. Use `Alt+1` and `Alt+2` to jump between them. Close the second tab with the keyboard, bring it back, then put a third address, `man.voidlinux.org`, into the same tab without touching the mouse.

```hint
Ctrl+L selects the whole address, so whatever you type replaces it.
```

```answer
Super+D, type fire, Enter: Firefox opens.
Ctrl+L, type voidlinux.org, Enter.
Ctrl+T, type docs.voidlinux.org, Enter.
Alt+1 shows the first tab, Alt+2 the second.
Ctrl+W closes the second tab; Ctrl+Shift+T brings it back.
Ctrl+L, type man.voidlinux.org, Enter: the same tab now shows the manual pages.
```

## quiz
```quiz
q: Which keys jump to the address bar and select the whole address?
a: Ctrl+L
```

```quiz
q: Which keys go to the last tab, however many are open?
a: Alt+9
```

```quiz
q: You pressed Super+Shift+Q on Firefox and lost ten tabs. What brings them back?
a: Open Firefox again and press Ctrl+Shift+N: the closed window comes back with its tabs.
```

## mistakes
- Pressing `Super+Shift+Q` to close one tab: it closes the whole window. Use `Ctrl+W` for one tab.
- Clicking into the address bar and deleting the old address by hand: `Ctrl+L` selects all of it at once.
- Trying `Ctrl+1` to pick a tab: Firefox on Linux uses `Alt+1`.

## next
Next, the address bar as a search box, finding a word in a page, and your history and downloads.
