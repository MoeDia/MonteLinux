---
id: c-memory-bugs
title: Memory bugs: ASan and valgrind catch them
part: programming
order: 1250
minutes: 25
needs: [c-malloc-free]
---
## idea
Four memory bugs cause most of C's trouble, and a large share of the serious security holes in big C and C++ programs:

- Overflow: reading or writing past the end of a block.
- Use after free: touching a block after its `free`.
- Double free: freeing one block twice.
- Leak: never freeing a block.

The first three may do nothing visible for weeks, then break something far away. So you build with a checker that stops at the first wrong byte.

Your gcc line has one. `-fsanitize=address` builds AddressSanitizer, ASan, into the program: every load and store is checked. On Void it needs the `libsanitizer-devel` package (`sudo xbps-install libsanitizer-devel`); gcc does not pull it in by itself. The `ERROR` line of its report names the bug: `heap-buffer-overflow`, `heap-use-after-free` or `attempting double-free`. The first `#` line naming your file gives the function and line. At exit it lists blocks never freed: `Direct leak of 4 byte(s)`.

```term AddressSanitizer
a checker gcc builds in with `-fsanitize=address`. It stops at the first bad memory access.
```

gcc catches some bugs before the run: `free(p)` then `p[0]` in one function is a `-Wuse-after-free` warning, and `-Werror` stops it. ASan catches the rest, across functions.

valgrind is a second checker. It runs a build without `-fsanitize` on a simulated CPU, many times slower. It does not stop: it reports every bug, and with `--leak-check=full` the bytes "definitely lost".

```term valgrind
runs an unchanged program on a simulated CPU and reports every bad access and leak, slowly.
```

## example
A habit that makes two bugs harmless: free through the pointer's address and leave `nullptr` behind. In `~/code/c`, make `drop.c`:

```c
#include <stdio.h>
#include <stdlib.h>

void drop(int **p)
{
    free(*p);
    *p = nullptr;
}

int main(void)
{
    int *best = malloc(sizeof *best);
    if (best == nullptr) {
        return 1;
    }
    *best = 1230;
    printf("best %d\n", *best);
    drop(&best);
    drop(&best);
    printf("best is %s\n", best == nullptr ? "gone" : "still here");
    return 0;
}
```

Build it with your gcc line, ending in `-o drop drop.c`, and run `./drop`:

```output
best 1230
best is gone
```

The second `drop` frees `nullptr`, which does nothing. `int **p` is the address of a pointer, so drop can change the caller's own pointer. `c ? a : b` is Python's `a if c else b`. Delete the line `*p = nullptr;`, build and run again: ASan stops with `attempting double-free`.

## exercise
This program has three memory bugs. Type it into `scores.c`, and copy it with `cp scores.c broken.c` for later. Build and run `scores.c`. Fix the bug ASan reports, build, run, and repeat until ASan says nothing.

```c
#include <stdio.h>
#include <stdlib.h>

int *week(void)
{
    int *days = malloc(5 * sizeof *days);
    if (days == nullptr) {
        return nullptr;
    }
    for (int i = 0; i <= 5; i++) {
        days[i] = 20 + i * 5;
    }
    return days;
}

int total(int *days)
{
    int sum = 0;
    for (int i = 0; i < 5; i++) {
        sum += days[i];
    }
    free(days);
    return sum;
}

int main(void)
{
    int *days = week();
    int *goal = malloc(sizeof *goal);
    if (days == nullptr || goal == nullptr) {
        return 1;
    }
    *goal = 150;
    printf("total %d minutes\n", total(days));
    printf("first day %d minutes\n", days[0]);
    printf("goal %d met\n", *goal);
    return 0;
}
```

It must print exactly:

```text
total 150 minutes
first day 20 minutes
goal 150 met
```

Last, build `broken.c` without the checker, `gcc -std=c23 -Wall -Wextra -g -o broken broken.c`, and run `valgrind --leak-check=full ./broken`. Find all three bugs in one report.

```hint
ASan reports one at a time: first a heap-buffer-overflow in week (look at the loop's test), then a heap-use-after-free in main (who freed days?), then a leak of 4 bytes.
```

```answer
The loop stops at 4, total only reads, and main frees each block once, after its last use.

#include <stdio.h>
#include <stdlib.h>

int *week(void)
{
    int *days = malloc(5 * sizeof *days);
    if (days == nullptr) {
        return nullptr;
    }
    for (int i = 0; i < 5; i++) {
        days[i] = 20 + i * 5;
    }
    return days;
}

int total(const int *days)
{
    int sum = 0;
    for (int i = 0; i < 5; i++) {
        sum += days[i];
    }
    return sum;
}

int main(void)
{
    int *days = week();
    int *goal = malloc(sizeof *goal);
    if (days == nullptr || goal == nullptr) {
        free(days);
        free(goal);
        return 1;
    }
    *goal = 150;
    printf("total %d minutes\n", total(days));
    printf("first day %d minutes\n", days[0]);
    printf("goal %d met\n", *goal);
    free(days);
    free(goal);
    return 0;
}

valgrind on broken shows "Invalid write of size 4", "Invalid read of size 4" and "definitely lost: 4 bytes in 1 blocks", and the three lines print anyway.
```

## quiz
```quiz
q: Which kind of memory bug is touching a block after its `free`?
a: Use after free.
```

```quiz
q: Which checker runs an unchanged program on a simulated CPU?
a: valgrind
```

```quiz
q: Which flag adds AddressSanitizer to a gcc build?
a: `-fsanitize=address`
```

## mistakes
- Reading only the last lines of an ASan report. The `ERROR` line says what; the first `#` line with your file says where.
- Freeing inside a helper that should only read. The caller still uses the block; free it where it was made, after its last use.
- Running valgrind on an ASan build. The two get in each other's way; build without `-fsanitize` first.

## next
Next, preprocess, compile, link: headers and two files that make one program.
