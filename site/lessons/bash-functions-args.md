---
id: bash-functions-args
title: A function in a script, with arguments
part: programming
order: 610
minutes: 13
needs: [bash-pipes-redirects]
---
## idea
A shell function is a name for a few commands. Write the name, round brackets, then the commands between curly braces. Call it by its name, like any command, and put the arguments after it.

```term shell function
a name for some commands inside a script; run it by writing its name.
```

```term argument
a word written after a command or function name, handed to it as input.
```

Inside the function, the first argument is `$1`, the second `$2`, and so on. `$#` holds how many arguments came. Each call gives them new values, and they vanish when the function ends. An argument you leave out is not an error: its `$` name is just empty.

When bash reads the function it only remembers it. Nothing runs yet. A call sets `$1`, `$2` and `$#` for the function, runs its commands, and then puts the script's own values back.

A script itself gets arguments the same way: `./seek.sh passport` puts passport in the script's `$1`.

## example
In a terminal, type:

```bash
say() {
  echo "$1 is $2"
}
say passport packed
say umbrella missing
```

```output
passport is packed
umbrella is missing
```

`$#` counts the arguments:

```bash
f() { echo "$# arguments, the first is $1"; }
f a b c
```

```output
3 arguments, the first is a
```

## exercise
First, guess: with the example's `say`, what does `say charger` print, when the second argument is missing?

Then, in `~/code/bash`, write `funcs.sh`. It defines a function `line` that prints its first argument, a colon and a space, then its second argument. Call it twice, so the script prints `passport: yes` and `charger: no`. Run it.

Last, add a third call, `line umbrella`, with no second argument. Guess the line it prints, then run the script.

```hint
In one line: `line() { echo "$1: $2"; }`. The space before `}` and the `;` matter.
```

```answer
say charger prints "charger is " with nothing after it: $2 is empty.

funcs.sh:

#!/usr/bin/env bash
line() { echo "$1: $2"; }
line passport yes
line charger no

chmod +x funcs.sh
./funcs.sh

passport: yes
charger: no

line umbrella prints "umbrella: " and nothing after the colon, because $2 is empty.
```

## quiz
```quiz
q: Which name holds a function's first argument?
a: `$1`
```

```quiz
q: Which name holds how many arguments came?
a: `$#`
```

```quiz
q: An argument is left out. Is it an error?
a: No. Its name, such as `$2`, is just empty.
```

## mistakes
- Calling the function above its definition. Bash has not read it yet and says "command not found". Define functions at the top.
- Writing `line("passport", "yes")` with brackets and commas. Bash arguments are plain words after the name: `line passport yes`.
- Forgetting the quotes in `"$1"`. A value with a space becomes two words.

## next
Next, a small script that joins finding tools such as `rg` and `fd` with what you know.
