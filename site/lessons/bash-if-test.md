---
id: bash-if-test
title: If the test says yes
part: programming
order: 270
minutes: 14
needs: [bash-exit-codes]
---
## idea
`[` is a command. It asks a question and gives the code 0 for yes, 1 for no. `if` reads that code.

An `if` runs its test. If the test gives 0, the part after `then` runs. If not, the part after `else` runs, when there is one. `fi` closes the `if`: it is `if` written backwards.

```term test
a command with a yes or no answer: `[ -f name ]` is yes for a file, `[ -d name ]` for a folder, `[ a -gt b ]` when the number a is bigger.
```

`[ a = b ]` is yes when two texts match. `[ a -eq b ]` is yes when two numbers are equal. Numbers are compared with words such as `-gt` (greater than) and `-lt` (less than). `=` compares text, so `"10" = "9"` is simply false; a number test says 10 is bigger.

Spaces are part of the syntax. `[` is a program, and it must end with a `]` word. So `[ -f trip.txt ]` works; `[-f trip.txt]` does not. Put `"$n"` in quotes, so an empty value or a name with a space does not break the test.

All the tests are listed in `man test` and in `help test`.

## example
In `~/code/bash`, type:

```bash
cd ~/code/bash
echo "Kyoto" > trip.txt
n=3
if [ "$n" -gt 2 ]; then echo "big"; else echo "small"; fi
if [ -f trip.txt ]; then echo "trip.txt is a file"; fi
if [ -d trip.txt ]; then echo "folder"; else echo "not a folder"; fi
[ -f trip.txt ]; echo "code $?"
```

```output
big
trip.txt is a file
not a folder
code 0
```

## exercise
First, guess: type `[ 2 -gt 5 ]`, then `echo $?`. Why is the answer 1, and why does nothing else print?

Then, in `~/code/bash`, write `packing-check.sh`. It prints `packing list found` when `packing.txt` is a file, and `no packing list` when it is not. Use one `if` with an `else`. Run it. (If you have no `packing.txt` yet, make one: `echo passport > packing.txt`.)

Last, guess before you try: change `-f` to `-d` and run it again. What does it print? Put `-f` back.

```hint
`[ 2 -gt 5 ]` asks whether 2 is bigger than 5. A test prints nothing; it only answers with its code.
```

```answer
2 is not bigger than 5, so the test gives 1, and echo $? shows it. A test prints nothing: its whole answer is the code.

packing-check.sh:

#!/usr/bin/env bash
if [ -f packing.txt ]; then
  echo "packing list found"
else
  echo "no packing list"
fi

chmod +x packing-check.sh
./packing-check.sh

It prints "packing list found". With -d the test asks whether packing.txt is a folder. It is not, so the else part runs: "no packing list".
```

## quiz
```quiz
q: Which test asks whether a name is a folder?
a: `-d`, as in `[ -d name ]`.
```

```quiz
q: Which test asks whether the first number is bigger than the second?
a: `-gt`, as in `[ "$a" -gt "$b" ]`.
```

```quiz
q: Which word closes an `if`?
a: `fi`
```

## mistakes
- Writing `[-f file]`. Without the space after `[`, bash looks for a command named `[-f` and says "command not found". Put a space inside both brackets.
- Using `=` for numbers. `"10" = "9"` compares text, not size. Use `-gt`, `-lt` or `-eq` for numbers.
- Forgetting `fi`. Bash waits for it and the prompt shows a `>` sign. Type `fi` and Enter, or press Ctrl+C to start again.

## next
Next, bash loops, which repeat a command for each item in a list.
