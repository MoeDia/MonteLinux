---
id: c-make
title: make: build only what changed
part: programming
order: 1270
minutes: 25
needs: [c-compile-link]
---
## idea
A Makefile is a list of rules. Each rule has three parts:

```text
target: prerequisites
	recipe
```

```term target
the file a rule makes, named before its colon.
```

```term prerequisite
a file a target is made from. When it changes, the target is made again.
```

```term recipe
the commands under a rule that make its target. Each line starts with a Tab.
```

`make` starts at the first target, here `main`. main needs main.o and score.o; each of those needs its .c file and score.h. make walks down to the files you wrote, then works its way back up.

At each rule it compares times. Every file keeps the time its contents last changed, its mtime. A target that is missing, or older than one of its prerequisites, is made again; the rest is skipped. make never reads your code: it only compares those times.

```term mtime
the time a file's contents last changed. make compares these.
```

So change score.c, and make runs two lines: score.o, then main. main.o stays. Change score.h, and both objects are made again, as both files include it. Change nothing, and make says `make: 'main' is up to date.`

`CC = gcc` sets a make variable, and `$(CC)` puts its value in. `CFLAGS` holds the track's flags once, for every line.

make also knows by itself how to turn a .c into a .o, using your `CC` and `CFLAGS`. So `make streak` builds `streak` from `streak.c` with no rule at all.

## example
In `~/code/c`, next to score.h, score.c and main.c from the last lesson, start clean, then open a new Makefile:

```bash
cd ~/code/c
rm -f main *.o
nvim Makefile
```

Type this. Each recipe line starts with one press of Tab, not spaces.

```text
CC = gcc
CFLAGS = -std=c23 -Wall -Wextra -Werror -g -fsanitize=address,undefined -fno-sanitize-recover=all

main: main.o score.o
	$(CC) $(CFLAGS) -o main main.o score.o

main.o: main.c score.h
	$(CC) $(CFLAGS) -c main.c

score.o: score.c score.h
	$(CC) $(CFLAGS) -c score.c
```

Save, then run `make` twice, then touch score.c and run it again. `touch` sets a file's mtime to now, as a save does.

```bash
make
make
touch score.c
make
./main
```

```output
gcc -std=c23 ... -c main.c
gcc -std=c23 ... -c score.c
gcc -std=c23 ... -o main main.o score.o
make: 'main' is up to date.
gcc -std=c23 ... -c score.c
gcc -std=c23 ... -o main main.o score.o
average 1210
best 1230
```

make prints each gcc line in full; they are shortened here.

## exercise
Below the three rules, add two targets that name no file: `clean` removes main and every .o, and `run` needs main and runs it. Keep main's rule first, as make starts there. List both after `.PHONY:` on a line of its own, so a file called clean can never stop them. Then run `make clean`, then `make -s run`; `-s` stops make printing each command. You should see:

```text
average 1210
best 1230
```

Then predict: if you delete the recipe lines under main.o and score.o but keep both rule lines, what will `make clean` and `make` print?

```hint
clean's recipe is `rm -f main *.o`. run's prerequisite is main, its recipe `./main`. The last line is `.PHONY: clean run`.
```

```answer
Add at the end of the Makefile (each recipe line starts with a Tab):

clean:
	rm -f main *.o

run: main
	./main

.PHONY: clean run

Without the two recipes, make uses its own rule for .o files: it prints gcc, your flags, then -c -o main.o main.c, the same for score.o, then your link line. The rule lines still list score.h, so a change there still rebuilds both.
```

## quiz
```quiz
q: What is a file's last-change time called, the one make compares?
a: Its mtime.
```

```quiz
q: Which key starts every recipe line?
a: Tab
```

```quiz
q: Which special target lists targets that name no file?
a: `.PHONY`
```

## mistakes
- Spaces where the Tab goes. make stops with `missing separator`. This PC's Neovim types spaces for Tab in most files but keeps a real Tab in a file named `Makefile`. Elsewhere, Ctrl+V then Tab puts in a real Tab.
- Leaving a prerequisite out, such as score.h. Change it, and make calls a stale program up to date.
- No `.PHONY`. Make a file named clean, and `make clean` says `'clean' is up to date`.
- Old objects built with other flags. make compares times, not flags; run `make clean` after changing `CFLAGS`.

## next
Next, gdb: stop a running program at a line and look at its variables.
