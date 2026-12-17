---
id: c-stack-heap
title: Stack and heap: where values live, how long
part: programming
order: 1230
minutes: 25
needs: [c-structs]
---
## idea
A variable lives somewhere in RAM, and for a while. C has three places that matter: the stack, static memory and the heap.

The stack holds a function's own variables. Each call gets a fresh frame on top; when the function returns, its frame is gone. So `fresh` in the example starts at 0 on every call.

```term stack
memory for each call's own variables. A frame is added on a call and gone on its return.
```

A `static` variable lives in static memory: it is made once, before main, and lasts the whole run. So `count` keeps counting.

```term static
a variable made once that lasts the whole run, even when it is written inside a function.
```

The heap is memory you ask for while the program runs. `malloc` gives you bytes there and their address; they stay until you hand them back with `free`. Both come from `<stdlib.h>`. `sizeof *kept` asks for exactly the size of what kept points to. malloc can fail and give `nullptr`, so check it.

```term heap
memory asked for while the program runs. It stays until it is freed.
```

The stack is small and fast: about 8 MB on Linux (`ulimit -s` says 8192, in KB). A function that calls itself with no end fills it, and the program dies of a stack overflow. The heap can use the free RAM, but each `malloc` must find room and needs its own `free`.

Python decides all this for you and cleans up after you. C makes you choose, which is why it is fast and why it is easy to get wrong. The classic slip: handing back the address of a stack variable. Its frame is gone, so the address points at whatever the next call puts there.

## example
In `~/code/c`, make `stack.c`: three values with three lifetimes. One per call, one for the whole run, one until you free it.

```c
#include <stdio.h>
#include <stdlib.h>

int visit(void)
{
    static int count = 0;
    int fresh = 0;
    count++;
    fresh++;
    printf("count %d, fresh %d\n", count, fresh);
    return count;
}

int main(void)
{
    visit();
    visit();
    int *kept = malloc(sizeof *kept);
    if (kept == nullptr) {
        return 1;
    }
    *kept = visit();
    printf("kept %d on the heap\n", *kept);
    free(kept);
    return 0;
}
```

Build it with your gcc line, ending in `-o stack stack.c`, and run `./stack`:

```output
count 1, fresh 1
count 2, fresh 1
count 3, fresh 1
kept 3 on the heap
```

The kernel can show you where a running program keeps them. This asks for grep's own memory map; find `[heap]`, low, and `[stack]`, high:

```bash
grep -E 'heap|stack' /proc/self/maps
```

## exercise
Make `stack.c` hand out numbers. Write `int next_id(void)` that gives 1, then 2, then 3 on each call, using a `static`. Then write `int *new_score(int value)` that puts `value` in a malloc'd int and returns its address. In main, print three ids, then make a score of 42, print it, and free it. Print exactly:

```text
id 1
id 2
id 3
score 42 on the heap
```

Then a puzzle. In `gone.c`, write `int *make(void)` that returns `&n` for a local `int n = 5;`, and let main return `*make()`. Predict: does it build?

```hint
In next_id: `static int id = 0; id++; return id;`. In new_score: `int *score = malloc(sizeof *score);`, the nullptr check, `*score = value;`, `return score;`. In main keep it, `int *score = new_score(42);`, and `free(score);` after printing.
```

```answer
stack.c:

#include <stdio.h>
#include <stdlib.h>

int next_id(void)
{
    static int id = 0;
    id++;
    return id;
}

int *new_score(int value)
{
    int *score = malloc(sizeof *score);
    if (score == nullptr) {
        return nullptr;
    }
    *score = value;
    return score;
}

int main(void)
{
    for (int i = 0; i < 3; i++) {
        printf("id %d\n", next_id());
    }
    int *score = new_score(42);
    if (score == nullptr) {
        return 1;
    }
    printf("score %d on the heap\n", *score);
    free(score);
    return 0;
}

gone.c does not build. gcc says "function returns address of local variable", and -Werror stops it: n's frame is gone the moment make returns.
```

## quiz
```quiz
q: Which keyword makes a variable inside a function last the whole run?
a: `static`
```

```quiz
q: Which call gives back memory from `malloc`?
a: `free`
```

```quiz
q: Which one is cleared when a function returns, the stack frame or the heap block?
a: The stack frame. A heap block stays until it is freed.
```

## mistakes
- Returning `&` of a local variable. Its frame is gone; gcc refuses. Use the heap, or let the caller pass a pointer in.
- A `malloc` with no `free`. The bytes stay taken until the program ends; AddressSanitizer reports the leak at exit.
- Using a malloc'd pointer without checking it for `nullptr`.

## next
Next, malloc and free in full: memory you ask for, use and give back, and a list that grows.
