---
id: bash-loops
title: Do it for each one
part: programming
order: 280
minutes: 14
needs: [bash-if-test]
---
## idea
`for` takes a name and a list. The commands between `do` and `done` run once for each item, with the name set to that item.

```term loop
lines that run again and again: once for each value (`for`), or while a condition holds (`while`).
```

The shape is `for name in list; do ... done`. The list can be words you type, or a pattern such as `*.txt`. The `*` is not a name: bash looks at the folder and writes in every file whose name matches. So `for f in *.txt` runs once for each file ending in `.txt`.

```term glob
a pattern with `*` or `?` that bash replaces with the matching file names before the command runs.
```

A loop does not stop by itself. It ends when the list has no more items. If the list is empty, the body never runs.

Bash reads the whole loop first, then runs the body for each item in order. The name is set before each run, so `$item` means the item of that run. The body can be any command, even an `if`. A loop plus a test is the usual way to go through a list of files, one by one.

Quote the name when it can hold a space: `"$f"` passes one file even if its name has a space in it.

## example
In `~/code/bash`, type:

```bash
cd ~/code/bash
for city in Kyoto Osaka Nara
do
  echo "visit $city"
done
for f in *.txt
do
  echo "found $f"
done
```

```output
visit Kyoto
visit Osaka
visit Nara
found packing.txt
found trip.txt
```

The second loop lists the `.txt` files in your folder, so yours may show other names.

## exercise
First, guess: how many lines does `for n in 1 2 3; do echo "run $n"; done` print, and what is the last one? Type it and see.

Then, in `~/code/bash`, write `loop-pack.sh`. For each of passport, charger and umbrella, it prints `<item>: packed` if the item is in `packing.txt`, and `<item>: missing` if not. Use one `for` loop, `grep -q`, `&&` and `||`. Your `packing.txt` should hold the two lines passport and charger.

Last, add a fourth item, sandwich, to the list. Which line does it add, and why does the rest of the loop need no change?

```hint
`grep -q` prints nothing; its code decides which `echo` runs: `grep -q "$item" packing.txt && echo ... || echo ...`.
```

```answer
Three lines print; the last is "run 3".

loop-pack.sh:

#!/usr/bin/env bash
for item in passport charger umbrella; do
  grep -q "$item" packing.txt && echo "$item: packed" || echo "$item: missing"
done

chmod +x loop-pack.sh
./loop-pack.sh

passport: packed
charger: packed
umbrella: missing

With sandwich added, it also prints "sandwich: missing". The body works for any item, so only the list changes.
```

## quiz
```quiz
q: Which word ends the body of a loop?
a: `done`
```

```quiz
q: How many times does `for x in a b c` run its body?
a: Three times, once for each item.
```

```quiz
q: In `*.txt`, which sign matches any name?
a: `*`
```

## mistakes
- Forgetting `done`. Bash waits for it, and the prompt shows a `>` sign. Type `done`, or press Ctrl+C to start again.
- Using `$item` before the loop. The name is set by the `for` line only, so it is empty above it.
- Expecting `*.txt` to stay a pattern. Bash replaces it with the matching files. With no match at all, it keeps the pattern as the word `*.txt`, and the loop runs once with that word.

## next
Next, pipes and redirects, which pass one command's answer to another or into a file.
