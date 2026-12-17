---
id: proj-snake
title: The snake game and make test
part: programming
order: 1420
minutes: 25
needs: [proj-habits]
---
## idea
A project has one command that proves it works. In C that is often `make test`, which builds and runs the tests. Nobody has to remember the steps, so everybody runs them.

C's `assert` is the twin of Python's. True: nothing happens. False: the program stops and says which line.

A test can be small or big.

```term unit test
a test of one small piece alone, such as one function
```

`assert(hits_wall(-1, 5))` belongs to a unit test. When it fails, you know which function is wrong. But every piece can be right, and the pieces still not fit.

```term integration test
a test of the pieces together, such as the whole program run the way a user runs it
```

Running `./snake` and looking at what it prints is an integration test. It says less about where a fault is, and more about whether the game works. So a project has many unit tests, which are quick, and a few integration tests.

`make` stops at the first command whose exit code is not 0. A failed `assert` ends that way, and so does a `grep` that finds nothing. `.PHONY: test` tells make that `test` is not a file; without it, a file named `test` would make `make test` say it is up to date, and test nothing.

## example
One rule of the snake game, a test for it, and a Makefile that builds and runs the test at one command. Save this as `game.c`:

```c
bool hits_wall(int x, int y)
{
    return x < 0 || x >= 40 || y < 0 || y >= 20;
}
```

And this as `test.c`:

```c
#include <assert.h>
#include <stdio.h>

bool hits_wall(int x, int y);

int main(void)
{
    assert(hits_wall(-1, 5));
    assert(!hits_wall(39, 19));
    puts("ok");
    return 0;
}
```
```bash
printf 'test: test.c game.c\n\tgcc -std=c23 -o test-run test.c game.c\n\t./test-run\n' > Makefile
make test
```
```output
gcc -std=c23 -o test-run test.c game.c
./test-run
ok
```

## exercise
Press Super+Enter: a terminal opens. Make the project, with a `.gitignore` for the two programs it builds:

```bash
mkdir -p ~/code/projects/snake && cd ~/code/projects/snake
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
printf 'snake\ntest-run\n' > .gitignore
git add .gitignore && git commit -m "add .gitignore"
```

The tests first. Save this as `game.h`:

```c
#ifndef GAME_H
#define GAME_H

bool hits_wall(int x, int y);

#endif
```

And this as `test.c`:

```c
#include <assert.h>
#include <stdio.h>
#include "game.h"

int main(void)
{
    assert(hits_wall(-1, 5));
    assert(hits_wall(40, 19));
    assert(!hits_wall(39, 19));
    puts("ok");
    return 0;
}
```

Save this as `Makefile`. Each recipe line starts with a Tab, not spaces:

```text
CFLAGS = -std=c23 -Wall -Wextra -Werror

snake: main.c game.c game.h
	gcc $(CFLAGS) -o snake main.c game.c

test: test.c game.c game.h snake
	gcc $(CFLAGS) -o test-run test.c game.c
	./test-run
	./snake | grep -x "board 40 by 20"

.PHONY: test
```

Commit the three as `add tests`. Run `make test`: `No rule to make target`, as `game.c` is missing. Write `game.c`: the example's lines, with `#include "game.h"` above them. Write `main.c`, a program that prints `board 40 by 20` and a newline. Run `make test` again. Commit both as `add code`. Write a `README.md` with `make && ./snake` under Run and `make test` under Tests, and commit it as `add README`.

Then predict: in `game.c`, change `>= 40` to `> 40`. Which test fails: the unit test, the integration test, or both? Run `make test`, then change it back.

```hint
grep -x wants the whole line to match, letter for letter. Compare main.c's text with the Makefile's.
```

```answer
game.c:
#include "game.h"

bool hits_wall(int x, int y)
{
    return x < 0 || x >= 40 || y < 0 || y >= 20;
}

main.c:
#include <stdio.h>

int main(void)
{
    printf("board 40 by 20\n");
    return 0;
}

make test then prints each command, and under them ok and board 40 by 20.

With > 40, the unit test fails: Assertion `hits_wall(40, 19)' failed, and make stops there. The integration test never runs. It would pass: the board is still 40 by 20.
```

## quiz
```quiz
q: Which command builds and runs a C project's tests?
a: make test
```
```quiz
q: What do you call a test of one function alone?
a: A unit test.
```
```quiz
q: What do you call a test of the whole program, run as a user runs it?
a: An integration test.
```

## mistakes
- Spaces in front of a recipe line: make says `missing separator`. Start each recipe line with a Tab.
- Only integration tests: one fails, and you search the whole program for the fault. Add a unit test for each piece.
- A test that prints FAIL and ends with exit code 0: make goes on as if all were well. Let a failed test end with an exit code that is not 0, as `assert` does.

## next
Next: the duplicate finder and its benchmark.
