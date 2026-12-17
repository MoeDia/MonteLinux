---
id: bash-variables-quotes
title: Names for values, quotes that keep them whole
part: programming
order: 250
minutes: 14
needs: [bash-first-script]
---
## idea
A variable in bash puts a value into a name: `book="Kokoro"`. There is no space on either side of the `=`.

```term expansion
bash putting a variable's value where its name stands with a `$` in front: `$book` becomes Kokoro.
```

Inside double quotes, bash still expands `$book`. Inside single quotes, nothing is expanded: every character stays as you typed it.

Without quotes, bash expands `$title` and then cuts the result at every space. So `touch $title` gets two words, Norwegian and Wood, and makes two files.

```term word splitting
bash cutting an unquoted value at each space, tab or new line, so it becomes several words.
```

Inside double quotes, the value stays one word. `touch "$title"` makes one file, named `Norwegian Wood`. So the habit is simple: write `"$name"`, in double quotes, every time.

Bash reads each line in steps. First it splits the line into words at the spaces, keeping quoted parts whole. Then it expands every `$name`. Then it splits the unquoted results again. Only then does it start the command. `touch` never sees your quotes: it only gets one word, or two.

## example
In a terminal, go to your practice folder, make an empty folder inside it and type these lines:

```bash
mkdir -p ~/code/bash/quotes && cd ~/code/bash/quotes
book="Kokoro"
author='Natsume Soseki'
echo "$author wrote $book"
echo 'Single quotes keep $book as it is'
title="Norwegian Wood"
touch $title
ls -1
```

```output
Natsume Soseki wrote Kokoro
Single quotes keep $book as it is
Norwegian
Wood
```

`printf '[%s]\n'` prints each word it gets inside brackets, one per line. It shows what a command really receives:

```bash
printf '[%s]\n' $title "$title"
```

```output
[Norwegian]
[Wood]
[Norwegian Wood]
```

## exercise
First, guess: with `city="Kyoto"`, what does `echo 'I am in $city'` print? And `echo "I am in $city"`? Type `city="Kyoto"`, then try both.

Then, in `~/code/bash`, write `shelf.sh` with five lines: the shebang; `title` set to Norwegian Wood; `author` set to Haruki Murakami; a `touch` that makes one file named after the title with `.txt` at the end; and an `echo` that prints `Haruki Murakami wrote Norwegian Wood`. Run it, then `ls`.

Last, find the bug. A friend wrote `title = "Kafka on the Shore"` and bash said `title: command not found`. Why? Fix the line and print the title.

```hint
In single quotes the `$` is only a character. For the bug, look at both sides of the friend's `=`.
```

```answer
'I am in $city' prints I am in $city. "I am in $city" prints I am in Kyoto.

shelf.sh:

#!/usr/bin/env bash
title="Norwegian Wood"
author="Haruki Murakami"
touch "$title.txt"
echo "$author wrote $title"

chmod +x shelf.sh
./shelf.sh
ls

ls shows one new file, Norwegian Wood.txt. It may be shown in quotes, to make clear the space is part of one name.

With spaces around the =, bash reads title as a command and = as its first word. The fix:

title="Kafka on the Shore"
echo "$title"
```

## quiz
```quiz
q: Which quotes let bash expand `$book`?
a: Double quotes. Single quotes keep every character as typed.
```

```quiz
q: How many files does `touch $title` make when `title="Norwegian Wood"`?
a: Two: Norwegian and Wood. The unquoted value is split at the space.
```

```quiz
q: What does bash try to run when you type `name = "Kokoro"`?
a: A command called `name`, with `=` and Kokoro as its words.
```

## mistakes
- Spaces around the `=`. Bash runs the name as a command and says "command not found". Write `name="value"` with no spaces.
- Single quotes around a variable. `'$book'` prints `$book`, not its value. Use double quotes when you want the value.
- A variable with no quotes. A space inside the value splits it into several words. Write `"$name"` every time.

## next
Next, every command answers with an exit code, and bash can act on it.
