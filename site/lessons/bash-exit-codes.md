---
id: bash-exit-codes
title: Every command answers with a number
part: programming
order: 260
minutes: 14
needs: [bash-variables-quotes]
---
## idea
Every command ends with a whole number, its answer to bash. 0 means it worked. Any other number means it did not.

```term exit code
the number a command ends with: 0 when it worked, 1 to 255 when it did not.
```

`$?` holds the exit code of the command just before. Read it at once: the next command, even an `echo`, replaces it.

Each program says what its numbers mean, in its `man` page under "EXIT STATUS". `grep` gives 0 when it found a line, 1 when it found none, and 2 on an error, such as a missing file.

Two signs act on the code. `A && B` runs B only if A gave 0. `A || B` runs B only if A did not give 0.

A script ends with the code of its last command. `exit 1` ends it at once, with the code 1.

On this PC the prompt reads the code too: after a failed command, the `❯` at the end of the prompt turns red. Scripts lean on codes all the time: they ask a program a question and act on its answer, without printing anything.

## example
Open a terminal with `Super+Return`. Make a practice folder and go into it:

```bash
mkdir -p ~/code/bash && cd ~/code/bash
```

`grep -q` looks for a word in a file. It prints nothing, as `-q` keeps it quiet, but it still answers:

```bash
echo "Kyoto Osaka Nara" > trip.txt
grep -q Kyoto trip.txt
echo "Kyoto: $?"
grep -q Sapporo trip.txt
echo "Sapporo: $?"
grep -q Nara trip.txt && echo "Nara is in the plan"
grep -q Hakone trip.txt || echo "Hakone is not"
```

```output
Kyoto: 0
Sapporo: 1
Nara is in the plan
Hakone is not
```

Now three codes one after another. Before the third, `grep` says what is wrong:

```bash
true; echo $?; false; echo $?; grep -q x /nothing-here; echo $?
```

```output
0
1
grep: /nothing-here: No such file or directory
2
```

## exercise
In `~/code/bash`, make a packing list and a script that checks one item on it.

First, guess: type `false` and press Enter. What colour is the `❯` now? Type `echo $?` twice. Why is the second answer 0?

Then open `nvim packing.txt`, press `i`, and write two lines: `passport` and `charger`. Press Esc, type `:wq` and press Enter. Open `nvim packed.sh` and write a script of five lines: the shebang; `item="passport"`; a `grep -q` line that prints `passport: packed` and ends with code 0 when the item is on the list; a line that prints `passport: missing`; and `exit 1`. Make it runnable, run it, and print its code.

Last, change `passport` to `umbrella` in the script. Before you run it, say what it will print and what `echo $?` will show.

```hint
`false` does nothing and fails. The first `echo $?` shows its code; the second shows the first echo's code.
```

```answer
After false the ❯ is red. echo $? prints 1, then 0: the second one reads the code of the first echo, which worked.

packed.sh:

#!/usr/bin/env bash
item="passport"
grep -q "$item" packing.txt && echo "$item: packed" && exit 0
echo "$item: missing"
exit 1

Run it:

chmod +x packed.sh
./packed.sh
echo $?

It prints "passport: packed", then 0.

With umbrella, grep finds no line and gives 1, so && skips the rest. The script prints "umbrella: missing" and echo $? shows 1.
```

## quiz
```quiz
q: Which exit code means a command worked?
a: 0. Every other number means it did not.
```

```quiz
q: Which variable holds the last command's exit code?
a: `$?`
```

```quiz
q: In `A || B`, when does B run?
a: Only when A fails, that is, when A's code is not 0.
```

## mistakes
- Reading `$?` after another command. It now holds that command's code, not the one you meant. Save it at once: `code=$?`.
- Reading 0 as a failure. In bash, 0 is the one code that means it worked.
- Leaving out `exit 1` at the end of a script. The script then ends with `echo`'s code, 0, even though the item is missing.

## next
Next, `test` and `if`, which read a code and choose what to do.
