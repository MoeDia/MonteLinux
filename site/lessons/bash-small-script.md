---
id: bash-small-script
title: A small script that finds things
part: programming
order: 310
minutes: 14
needs: [bash-functions-args, fzf-fd-ripgrep]
---
## idea
`rg` (ripgrep) searches inside files, and `fd` finds files by name. `fzf` lets you pick one line out of many, with the keyboard. They are small tools that do one job each. A script joins them with the pipes you know.

```term command substitution
`$(command)`: bash runs the command and writes what it printed in its place.
```

`n=$(rg -l red . | wc -l)` runs the whole pipe, and `n` gets its answer. A script can then use `n` like any name, in an `echo` or in an `if`.

Bash keeps the command's exit code too. So `$(rg -c word file || echo 0)` prints the count when `rg` finds the word, and 0 when it does not: with no match, `rg` prints nothing and ends with code 1, and `||` runs its right side only after a failure.

One script, three tools, no new language. The options of each tool are in `rg --help`, `fd --help` and `man fzf`.

## example
Make a small folder of its own, so other files do not get counted:

```bash
mkdir -p ~/code/bash/find && cd ~/code/bash/find
printf 'red\nblue\n' > a.txt
printf 'red\n' > b.txt
n=$(rg -l red . | wc -l)
echo "red is in $n files"
```

```output
red is in 2 files
```

`fd` finds the scripts you wrote in earlier lessons:

```bash
fd -e sh . ~/code/bash
```

It lists every file ending in `.sh` under `~/code/bash`.

## exercise
First, guess: in the example, if you search for blue instead of red, what is the count?

Then, in `~/code/bash`, write `seek.sh`. It takes one word as its argument, counts the lines of `packing.txt` that hold it with `rg -c`, and prints the word, a colon and the count. `./seek.sh passport` should print `passport: 1`.

Last, run `./seek.sh umbrella`. The count is empty: `rg` prints nothing when a word is missing. Change the script so it prints `umbrella: 0`.

```hint
The script's own first argument is `$1`. Keep it in a name: `word=$1`.
```

```answer
blue is in one file, so the count is 1.

seek.sh:

#!/usr/bin/env bash
word=$1
n=$(rg -c "$word" packing.txt || echo 0)
echo "$word: $n"

chmod +x seek.sh
./seek.sh passport     prints passport: 1
./seek.sh umbrella     prints umbrella: 0

Without "|| echo 0", umbrella prints "umbrella: " with nothing after it. rg ends with code 1 when nothing matches, so || runs echo 0 only then.
```

## quiz
```quiz
q: Which tool finds files by their name?
a: `fd`
```

```quiz
q: Which tool searches inside files?
a: `rg` (ripgrep)
```

```quiz
q: Which signs keep what a command printed, so a name can hold it?
a: `$( )`, as in `n=$(wc -l < file)`.
```

## mistakes
- Spaces around the `=` in `n = $(...)`. Bash then runs a command called `n`. Write `n=$(...)`.
- Forgetting the quotes in `"$word"`. A word with a space breaks the search.
- Expecting `rg` to print 0. With no match it prints nothing and ends with code 1. Add `|| echo 0` when you need a number.

## next
Next, git, which keeps the history of your files so you can go back.
