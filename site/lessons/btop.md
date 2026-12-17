---
id: btop
title: btop, what the PC is doing
part: system
order: 420
minutes: 11
needs: [terminal-first-steps]
---

## idea
When the PC feels slow, or a fan gets loud, you want to know who is busy. btop shows it on one screen in the terminal, updated every second.

```term process
one running program; a program can run as several processes at once
```

btop draws four boxes:

- **cpu**: how busy each processor core is, and the temperature.
- **mem**: how much memory is used and free, and how full the disks are.
- **net**: how fast data comes in and goes out.
- **proc**: the list of processes, the busiest first.

On this PC `top` is a short name for `btop`, so either word starts it. Its settings are in `~/.config/btop/btop.conf`, with a theme in Void's colours in `~/.config/btop/themes/`.

The setting `vim_keys = True` is on, so `j` and `k` move down and up the list, like the arrow keys. Because `k` now moves, killing a process takes Shift: `K`.

The keys you need most:

- `F1` or `?`: the help screen with every key.
- `f`: filter the list by a word, such as `firefox`; `Enter` keeps the filter, `Delete` clears it.
- `t`: ask the chosen process to stop (btop asks you to confirm).
- `Esc` or `m`: the menu, with the options.
- `q`: quit.

Stopping a process is safe for your own programs: it is like closing the window. Do not stop processes you do not know; some keep the desktop running.

## example
Start btop, find Firefox, and leave.

```keys
top          btop fills the terminal with four boxes
f            a filter field opens over the process list
firefox      the list shows only Firefox's processes
Enter        the filter stays; you can move in the list again
Delete       the filter is cleared, every process is back
q            btop closes
```

```output
the cpu box at the top, mem and net below it on the left, the process list on the right
```

## exercise
Start something busy in one terminal, find it in btop from a second terminal, and stop it from btop.

In the first terminal, type `yes > /dev/null` and press `Enter`. It writes the letter y to nowhere, as fast as it can.

```hint
Filter by the name `yes`. Select it with `j` or `k`, then the key that stops a process.
```

```answer
Open a second terminal with Super+Return and type top.

The cpu box shows one core near 100 %. Press f, type yes and press Enter: the list shows the yes process. Select it with j or k, press t, then confirm.

In the first terminal, yes has stopped and the prompt is back. In btop, the busy core drops.
```

## quiz
```quiz
q: Which two words start btop on this PC?
a: btop and top
```

```quiz
q: Which key filters the process list by a word?
a: f
```

```quiz
q: Which key shows btop's help with every key?
a: F1 (or ?)
```

## mistakes
- Pressing `k` to kill a process: with vim keys on, `k` only moves up. Use `t` to stop it, or `K` to kill it.
- Stopping a process you do not recognise: the desktop may lose a part, such as the bar. Stop only what you started.
- Reading 100 % on one core as a problem: a game or a video encode uses the cores fully on purpose. Worry only when nothing you started is busy.

## next
Next you meet fastfetch, which prints the system at a glance.
