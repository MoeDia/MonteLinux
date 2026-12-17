---
id: c-compile-link
title: Preprocess, compile, link: one program
part: programming
order: 1260
minutes: 25
needs: [c-memory-bugs]
---
## idea
`gcc main.c score.c` looks like one step. It is four, and each has its own errors:

- Preprocess: `#include` pastes a file in, as text.
- Compile: each .c file, with what was pasted into it, becomes assembly on its own. No .c file sees another.
- Assemble: the assembly becomes an object file, `.o`: machine code with holes where other files' functions go.
- Link: the linker, `ld`, puts the objects and the C library together and fills every hole. The result is the program.

```term object file
one .c file compiled to machine code, a `.o`, with holes where other files' names go.
```

```term linker
joins object files and libraries into one program and fills each hole with the right address.
```

main.c is compiled alone, so before it calls `average` it must know its name, what it takes and what it gives. That line is a declaration. The function itself, with its body, is the definition, and it lives in exactly one .c file. A header holds the declarations, so every file that includes it agrees.

```term header
a .h file of declarations, pasted into each .c file that includes it.
```

The `#ifndef`, `#define` and `#endif` lines are an include guard. Pasted a second time into one file, score.h finds `SCORE_H` defined and adds nothing. Every header gets one, named after its file.

So an error names its step. A misspelt name gets the compiler's `implicit declaration of function`. A file left off the gcc line gets the linker's `undefined reference`. `printf`'s hole is filled last of all: it lives in the C library, `libc.so.6`, which is loaded when the program starts.

## example
One program in three files, in `~/code/c`. score.h says what `average` looks like:

```c
#ifndef SCORE_H
#define SCORE_H

int average(const int *scores, int count);

#endif
```

score.c says what it does:

```c
#include "score.h"

int average(const int *scores, int count)
{
    int sum = 0;
    for (int i = 0; i < count; i++) {
        sum += scores[i];
    }
    return sum / count;
}
```

main.c uses it:

```c
#include <stdio.h>
#include "score.h"

int main(void)
{
    int week[] = {1200, 1208, 1215, 1199, 1230};
    printf("average %d\n", average(week, 5));
    return 0;
}
```

Build both .c files with your gcc line, ending in `-o main main.c score.c`, and run `./main`:

```output
average 1210
```

To see the paste itself, stop gcc after step one. `-E` stops after the preprocessor; `-P` leaves out its line markers:

```bash
gcc -std=c23 -E -P score.c
```

The first line it prints is the declaration from score.h.

## exercise
Add `best`: it takes the same two arguments and gives the highest score. Declare it in score.h, define it in score.c, and print both from main. Build and run. Print exactly:

```text
average 1210
best 1230
```

Then build in steps. `-c` stops after step three, the object file. Run `gcc -std=c23 -Wall -Wextra -Werror -c score.c`, then the same with main.c. Run `nm main.o`: `U` marks a hole, `T` a function this file defines. Last, link main.o alone with `gcc -o main2 main.o`. Which program complains, and which names does it miss?

```hint
In score.h, under average's line: `int best(const int *scores, int count);`. In score.c: `int top = scores[0];`, then a loop from 1 that keeps the bigger, then `return top;`.
```

```answer
score.h:

#ifndef SCORE_H
#define SCORE_H

int average(const int *scores, int count);
int best(const int *scores, int count);

#endif

Add to score.c:

int best(const int *scores, int count)
{
    int top = scores[0];
    for (int i = 1; i < count; i++) {
        if (scores[i] > top) {
            top = scores[i];
        }
    }
    return top;
}

Add to main.c, under the first printf:

    printf("best %d\n", best(week, 5));

nm main.o shows U average, U best, T main and U printf. Linked alone, ld says "undefined reference to `average'" and to `best'. The linker complains, not the compiler: main.c compiled fine.
```

## quiz
```quiz
q: Which gcc flag stops after the preprocessor?
a: `-E`
```

```quiz
q: Which gcc flag makes an object file and stops before linking?
a: `-c`
```

```quiz
q: Which program, two letters long, fills the holes in object files?
a: `ld`, the linker.
```

## mistakes
- Putting a function's body in a header. Two .c files include it, and the linker finds it twice: `multiple definition`. Keep bodies in one .c file.
- Leaving a .c file off the gcc line. The linker says `undefined reference`.
- Writing a header with no include guard. Pasted twice into one file, its types are declared twice and the build stops.

## next
Next, make: a Makefile that builds only what changed.
