---
id: c-malloc-free
title: malloc and free: ask, use, give back
part: programming
order: 1240
minutes: 25
needs: [c-stack-heap]
---
## idea
An array's size is fixed when you write the code. The heap lets the run decide: five games today, fifty tomorrow.

`malloc(n)` gives you n bytes and their address, or `nullptr` when there is no room. The bytes hold leftovers until you write them. For n ints, ask for `n * sizeof *p`: the size of what p points to, so the line stays right if the type changes.

```term malloc
asks the heap for bytes and gives their address, or nullptr. They hold leftovers until written.
```

`calloc(count, size)` does the same for count things of one size, and sets every byte to 0. `realloc(p, size)` makes a block bigger or smaller. It may have to move it: then it copies your values to the new place, frees the old one, and gives the new address. If it fails, it gives `nullptr` and the old block is still yours. So keep the old address until realloc succeeds; that is why the example writes into `bigger` first.

```term realloc
resizes a heap block, moving and copying it when it must. On failure the old block stays as it was.
```

Every block gets exactly one `free`, after its last use. `free(nullptr)` does nothing, so a pointer set to `nullptr` and never filled is safe to free.

Doubling the room, not adding one, keeps the copies rare: five scores cost two reallocs, a thousand cost nine.

malloc lives in the C library, glibc, not in the kernel. It asks the kernel for memory in big pieces and cuts them into your blocks. Next to each block it keeps a few bytes of its own, such as the block's size for `free`. Writing past your block lands on that record, and the program breaks later, somewhere else.

## example
In `~/code/c`, make `grow.c`: a list of scores that starts with room for two and doubles when it is full.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    size_t count = 0, room = 2;
    int *scores = malloc(room * sizeof *scores);
    if (scores == nullptr) {
        return 1;
    }
    int games[] = {1200, 1208, 1215, 1199, 1230};
    for (size_t i = 0; i < 5; i++) {
        if (count == room) {
            room *= 2;
            int *bigger = realloc(scores, room * sizeof *scores);
            if (bigger == nullptr) {
                free(scores);
                return 1;
            }
            scores = bigger;
            printf("room for %zu\n", room);
        }
        scores[count++] = games[i];
    }
    printf("%zu scores, last %d\n", count, scores[count - 1]);
    free(scores);
    return 0;
}
```

Build it with your gcc line, ending in `-o grow grow.c`, and run `./grow`:

```output
room for 4
room for 8
5 scores, last 1230
```

`ldd ./grow` lists the libraries the program loads. Your gcc line added `libasan`: AddressSanitizer brings its own malloc and free, which watch every byte.

## exercise
Write `join.c` with `char *join(const char *first, const char *last)`. It gives a new string on the heap: first, a space, then last. `const` says join only reads through those pointers. Measure both with `strlen`, malloc exactly what is needed (do not forget the byte for `'\0'`), and copy with `memcpy`, all from `<string.h>`. In main, join `"green"` and `"tea"`, print the result and its length, then free it. Print exactly:

```text
green tea
length 9
```

Before you start, a prediction: in `grow.c`, what would print if `room` started at 1?

```hint
With two lengths a and b, the new string needs `a + 1 + b + 1` bytes. `memcpy(name, first, a);`, then `name[a] = ' ';`, then `memcpy(name + a + 1, last, b);`, then `name[a + 1 + b] = '\0';`.
```

```answer
join.c:

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *join(const char *first, const char *last)
{
    size_t a = strlen(first), b = strlen(last);
    char *name = malloc(a + 1 + b + 1);
    if (name == nullptr) {
        return nullptr;
    }
    memcpy(name, first, a);
    name[a] = ' ';
    memcpy(name + a + 1, last, b);
    name[a + 1 + b] = '\0';
    return name;
}

int main(void)
{
    char *name = join("green", "tea");
    if (name == nullptr) {
        return 1;
    }
    printf("%s\n", name);
    printf("length %zu\n", strlen(name));
    free(name);
    return 0;
}

grow.c from 1 prints: room for 2, room for 4, room for 8, then 5 scores, last 1230.
```

## quiz
```quiz
q: Which call gives memory with every byte set to 0?
a: `calloc`
```

```quiz
q: Which call makes a heap block bigger, moving it if it must?
a: `realloc`
```

```quiz
q: What does `free(nullptr)` do?
a: Nothing. It is safe.
```

## mistakes
- Writing `malloc(n)` for n ints. That is n bytes. Write `n * sizeof *p`.
- Writing `p = realloc(p, size);`. When realloc fails, the old block is lost and never freed. Keep the result in a second pointer first.
- Forgetting the byte for `'\0'` when a string goes on the heap.

## next
Next, memory bugs: writing past the end, using freed memory, freeing twice, forgetting to free, and the tools that catch each one.
