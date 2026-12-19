---
id: how-a-command-runs
title: What happens when you press Enter
part: system
order: 240
minutes: 13
needs: [help-man-tldr]
---

## idea
When you type a word and press `Enter`, bash must decide what that word is. It checks four kinds, in this order.

```term alias
a short name that bash swaps for a longer command before it runs; set in ~/.bashrc
```

```term function
a small named piece of shell code, also set in ~/.bashrc, that runs inside the shell
```

```term builtin
a command bash does itself, with no program file, such as pwd or echo
```

```term PATH
the list of folders bash searches, from left to right, for a program with the typed name
```

First come aliases. On this PC `ls` becomes `eza --group-directories-first`, `cat` becomes `bat --paging=never`, `top` becomes `btop`, `lg` becomes `lazygit`, and `vi` and `vim` become `nvim`. Then functions: `update` is one, and it updates the system, cleans up and refreshes the icons. Then builtins. Last, bash reads `PATH` and looks in each folder for a file with that name. The first match wins.

Your `PATH` starts with `~/.local/bin`, your own scripts: `shot`, `record`, `level`, `power` and the rest that your keys call. The system folders such as `/usr/bin` come after. So a script of yours named like a system program would win; pick new names.

```term process
a program while it runs; it gets a number, its PID, and the PID of the process that started it
```

A program on the disk is only a file. When bash runs it, the system loads it into memory as a process. bash waits until it ends, reads its exit code, and draws the prompt again.

`type` tells you which of the four a word is. `command -v` prints only where it is found. `command ls` skips the alias and runs the plain program.

## example
Ask bash about four words.

```bash
type ls
type pwd
type shot
command -v btop
```
```output
ls is aliased to `eza --group-directories-first'
pwd is a shell builtin
shot is /home/you/.local/bin/shot
/usr/bin/btop
```

## exercise
Find out what `update` is and what it runs, without running it. Then print your `PATH` and say which folder comes first. Last, list your home once with the alias and once with the plain `ls`, and say what differs.

```hint
type prints the whole body of a function. echo prints a variable when you put $ in front of its name.
```

```answer
type update        update is a function, followed by its body:
                   sudo, xbps-install and the cleaning up, then icons
echo $PATH         /home/you/.local/bin first, then the system folders, joined by :
ls                 eza: folders first, in colour
command ls         the plain ls: names in alphabetical order, no colour, folders mixed in
```

## quiz
```quiz
q: Which comes first when bash looks up a word: an alias or a program in PATH?
a: The alias.
```
```quiz
q: Which folder is first in PATH on this PC?
a: ~/.local/bin
```
```quiz
q: How do you run the real ls, skipping the alias?
a: command ls
```
```quiz
q: What is a process?
a: A program while it runs, with its own number, the PID.
```

## mistakes
- Expecting `cat` to behave like plain cat in a script you copied: in your shell it is bat. Use `command cat` when you need the plain one.
- Naming your own script after a system command and putting it in `~/.local/bin`: it hides the real one. Check a new name with `type` first; `bash: type: ... not found` means it is free.
- Editing `~/.bashrc` and expecting open terminals to see it: each terminal reads it once at the start. Open a new terminal, or type `source ~/.bashrc`.

## next
Next you let the keys remember for you: `Tab` finishes names and `Ctrl+R` finds old commands.
