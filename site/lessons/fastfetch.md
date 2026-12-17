---
id: fastfetch
title: fastfetch, the system at a glance
part: system
order: 430
minutes: 9
needs: [what-void-is]
---

## idea
fastfetch prints a short card about this PC: the Void logo on the left, a few facts on the right. It is a quick way to see what you are running, for yourself or when someone asks.

Its settings are one file, `~/.config/fastfetch/config.jsonc`. On this PC it shows:

- the Void logo, in light grey and Void's two greens;
- four lines: `os` (the system's name), `wm` (the window manager, Sway, and its version), `shell` (bash and its version) and `up` (how long since the PC started).

```term JSONC
a settings format of names and values in braces and brackets, which also allows comments starting with //
```

Each line on the right is a **module**. fastfetch knows many more: the kernel, the memory, the processor, the graphics card, the disks and others. `fastfetch --list-modules` lists them all. To add one, you add one entry to the `modules` list in the file, such as:

```text
{ "type": "memory", "key": "mem" },
```

`type` picks the module. `key` is the short name printed before it.

The file is strict about punctuation. Every entry in the list ends with a comma, except the last. A missing or extra comma, or a missing quote, makes fastfetch complain instead of printing the card.

## example
Print the card.

```bash
fastfetch
```

```output
the Void logo, and beside it:
os     Void
wm     Sway 1.x
shell  bash 5.x
up     2 hours, 5 mins
```

Your version numbers and time will differ.

## exercise
Add two lines to the card: the kernel, with the key `kernel`, and the memory, with the key `mem`. Put them after `up`. Run fastfetch to see them.

```hint
Open the file with `nvim ~/.config/fastfetch/config.jsonc`. The `up` entry is the last in the list now, so it has no comma after it yet.
```

```answer
In the modules list, the end becomes:

{ "type": "uptime", "key": "up" },
{ "type": "kernel", "key": "kernel" },
{ "type": "memory", "key": "mem" }

Note the new comma after the uptime entry, and none after the last one. Save with :wq and run fastfetch. Two new lines appear: the 6.18 kernel, and the memory used of the total.
```

## quiz
```quiz
q: Where is fastfetch's settings file?
a: ~/.config/fastfetch/config.jsonc
```

```quiz
q: Which command lists every module fastfetch knows?
a: fastfetch --list-modules
```

```quiz
q: In the modules list, which entry has no comma after it?
a: The last one.
```

## mistakes
- Forgetting the comma after the entry that used to be last: fastfetch reports an error in the file. Add the comma.
- Typing a module name that does not exist: fastfetch complains about an unknown module. Copy the name from `fastfetch --list-modules`.
- Expecting a long key to line up: `"width": 7` in the file keeps the keys 7 wide. A longer key pushes its value to the right.

## next
Next you learn how to update this PC with xbps.
