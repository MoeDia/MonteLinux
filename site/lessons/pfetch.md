---
id: pfetch
title: pfetch, the system at a glance
part: system
order: 430
minutes: 7
needs: [what-void-is]
---

## idea
pfetch prints a small card about this PC: Void's logo on the left, a few facts on the right. It is a quick way to see what you are running, for yourself or when someone asks.

It is one short shell script, `/usr/bin/pfetch`, with no settings file. It reads its settings from environment variables, which this PC sets in `~/.bashrc`:

```text
export PF_INFO='ascii os kernel uptime pkgs memory' PF_COL1=2 PF_COL2=7
```

```term environment variable
a name with a value that a program receives from the shell that starts it, set with export
```

- `PF_INFO` lists what to print, in order: `ascii` is the logo, and each other word is one line. pfetch also knows `title` (your name and the computer's), `host` (the machine's model), `shell`, `editor`, `de` and `palette` (a strip of the terminal's colours).
- `PF_COL1` is the colour of the names, `PF_COL2` the colour of the values: numbers 0 to 7 from the terminal's palette. 2 is green, 7 is the plain text colour.

A word pfetch does not know is skipped without a message, so a typo just leaves a line out.

## example
Print the card.

```bash
pfetch
```

```output
the Void logo, and beside it:
os      Void Linux
kernel  6.18.x
uptime  1h 30m
pkgs    948
memory  902M / 3406M
```

Your numbers will differ. `pkgs` counts the packages xbps has installed.

## exercise
Try a card with your name and the computer's on top, without changing `~/.bashrc`: set `PF_INFO` for one run only.

```hint
A variable written before a command, on the same line, applies to that command alone.
```

```answer
PF_INFO='ascii title os kernel uptime pkgs memory' pfetch

The first line now reads your name @ the computer's name. The next pfetch, without the variable in front, prints the usual card. To keep a change, edit the export line in ~/.bashrc with nvim and open a new terminal.
```

## quiz
```quiz
q: Where does pfetch get its settings from?
a: Environment variables, set on this PC by an export line in ~/.bashrc.
```

```quiz
q: Which variable chooses the lines pfetch prints?
a: PF_INFO
```

```quiz
q: What happens if PF_INFO holds a word pfetch does not know?
a: That word is skipped, silently.
```

## mistakes
- Editing `~/.bashrc` and expecting the open terminal to change: it read the file when it started. Open a new terminal, or run `. ~/.bashrc`.
- Forgetting the quotes around the list: `PF_INFO=ascii os` sets only `ascii` and then tries to run `os` as a command. Quote the whole list.
- Looking for a settings file: pfetch has none. Everything is in the variables.

## next
Next you learn how to update this PC with xbps.
