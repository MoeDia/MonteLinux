---
id: help-man-tldr
title: Ask the command itself
part: system
order: 230
minutes: 12
needs: [reading-errors]
---

## idea
You never need to guess what a command can do. Three places answer, from the quickest to the most complete.

```term --help
an option most programs accept: they print their options and how to call them, then stop
```

```term man page
the full manual of a command: every option, the files it reads, its exit codes
```

```term tldr
a short page of common examples for a command, written for people in a hurry
```

`--help` is the nearest. Its first lines show the usage: the command, then its options in `[ ]`, then what it works on. A long help scrolls past; send it through `less` to read it a page at a time: `wc --help | less`.

`man wc` opens the manual. On this PC manuals are shown through bat, so headings and options are in colour, and you read them in the pager `less`. Inside it, `Space` goes down a page, `b` goes back, `/` and a word searches, `n` jumps to the next match, and `q` leaves.

```term pager
a program that shows long text one screen at a time; here it is less
```

Void's own commands have good manuals: `man xbps-install`, `man sv`. The same pages are online at man.voidlinux.org.

`tldr wc` shows a few common uses with real examples. It is quick, but it shows only the common cases, so check a rare option in `man` before you trust it. The first time, tldr may need the internet once to fetch its pages; `tldr --help` lists what it can do.

When none of them helps, the program's name plus `--version` at least tells you which version you have, so you read the right documentation.

## example
Count the lines of a file, learning the option from the help.

```bash
echo Kyoto > plan.txt
wc --help | head -n 1
wc -l plan.txt
```
```output
Usage: wc [OPTION]... [FILE]...
1 plan.txt
```

## exercise
Open the manual of `wc` and find which option counts words. Leave the manual. Then open the manual of `sv`, Void's service tool, and search it for the word `status`. What does `sv status` report? Leave again.

```hint
In the manual, / starts a search and n jumps to the next match.
```

```answer
man wc           then /words and Enter: -w, --words prints the word counts
q                leaves the manual
man sv           then /status and Enter: sv status reports the current status of
                 the service (and of its log service, if it has one)
q
```

## quiz
```quiz
q: Which option asks most programs to list their options?
a: --help
```
```quiz
q: Which key leaves a man page?
a: q
```
```quiz
q: tldr shows an example with an option you have never seen. Where do you check what it does?
a: In the man page: man and the command's name.
```

## mistakes
- Guessing an option because another command uses it: `-l` counts lines in `wc` but means something else elsewhere. Look it up.
- Staying stuck in a manual: the terminal waits for `q`. Press `q` to leave.
- Typing `help wc`: `help` is bash's own help, only for commands built into bash. Use `wc --help` or `man wc`.

## next
Next you see what really happens between pressing `Enter` and the answer.
