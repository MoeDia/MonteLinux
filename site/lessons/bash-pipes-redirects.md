---
id: bash-pipes-redirects
title: Pass the answer along
part: programming
order: 290
minutes: 14
needs: [bash-loops, copy-move-remove]
---
## idea
Each program reads from one place and writes to another. By default it reads from the keyboard and writes to the screen. Signs change the places.

```term pipe
`a | b`: what a prints becomes what b reads.
```

```term redirect
a sign that sends a command's input or output to a file: `a > f` replaces f with a's answer, `a >> f` adds it to the end, `a < f` makes a read from f.
```

A pipe chains programs into one line. `sort` sorts lines, and `head -n 1` keeps the first line of what it gets. So `sort trip.txt | head -n 1` shows the first name in alphabetical order.

The shell sets up the places before a program starts. It opens the file for `>` or `>>`, and it joins the two programs of a pipe with a channel in memory. The programs never know. `sort` just reads its input and writes its output, so the same `sort` works at the keyboard, in a file or in a pipe.

```term stderr
the third place a program writes to, for error messages; a pipe and `>` leave it on the screen.
```

The rule that trips people up: `>` is done before the program starts. So `sort f > f` empties `f` before `sort` reads it.

## example
In `~/code/bash`, type:

```bash
cd ~/code/bash
echo "Kyoto" > trip.txt
echo "Osaka" >> trip.txt
sort trip.txt | head -n 1
wc -l < trip.txt
```

```output
Kyoto
2
```

`>` made `trip.txt` new with one line; `>>` added a second. `wc -l` counts lines.

## exercise
First, guess: type `echo "one" > test.txt`, then `echo "two" >> test.txt`, then `cat test.txt`. What shows? Then `echo "three" > test.txt` and `cat test.txt` again: what changed, and why? Remove it with `rm test.txt`.

Then, in `~/code/bash`, write `pipe-count.sh` with three commands: sort `packing.txt` and keep its first line in a file `first.txt`; print `first.txt`; print how many lines `packing.txt` has, using `<`. Run it. Your `packing.txt` holds passport and charger.

Last, guess before you try: change `head -n 1` to `tail -n 1`. Which name does it print now?

```hint
The second `>` throws away both lines. For the script, the first line is a pipe whose end goes into a file: `sort ... | head ... > first.txt`.
```

```answer
cat shows one and two. After echo "three" > test.txt only three remains: > replaced the whole file.

pipe-count.sh:

#!/usr/bin/env bash
sort packing.txt | head -n 1 > first.txt
cat first.txt
wc -l < packing.txt

chmod +x pipe-count.sh
./pipe-count.sh

charger
2

Sorted, charger comes before passport. With tail -n 1 the script keeps the last line, passport, and first.txt now holds it, as > replaced the old line.
```

## quiz
```quiz
q: Which sign adds to a file instead of replacing it?
a: `>>`
```

```quiz
q: Which sign makes the left command's answer the right command's input?
a: `|`, the pipe.
```

```quiz
q: Where do error messages go?
a: To stderr, which stays on the screen even after a pipe or a `>`.
```

## mistakes
- Using `>` when you meant `>>`. The older lines are gone at once. Use `>>` to add.
- Writing into the file you read, as in `sort f > f`. The `>` empties `f` before `sort` reads it. Write to a new file, then `mv` it over the old one.
- Expecting a pipe to pass errors. Only normal output goes down the pipe; errors still show on the screen.

## next
Next, functions and arguments, which make a script do one job with any input.
