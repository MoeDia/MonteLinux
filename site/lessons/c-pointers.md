---
id: c-pointers
title: Pointers: a value that is an address
part: programming
order: 1200
minutes: 25
needs: [c-strings]
---
## idea
Every variable lives at an address, a byte's number in memory. A pointer is a variable that holds one. `int *p` reads "p points to an int".

```term pointer
a variable that holds an address. Its type says what lives there.
```

Two signs do all the work. `&total` gives total's address. `*p` goes to the address in p and uses what is there. So `*p = 25;` writes into total, and total prints 25. In a declaration, `int *p`, the star only says p's type; everywhere else, `*p` means "go there".

```term dereference
going to the address a pointer holds and using the value there: `*p`.
```

`add` in the example is your own function, written above main so main knows it; `void` means it gives nothing back. C hands a function copies of its arguments. Given a plain int, `add` would change its own copy. Given `&total`, it changes yours. That is how a C function hands back more than one result.

An array handed to a function arrives as a pointer to its first value, so there `sizeof` measures the pointer, 8 bytes. That is why a function that takes an array also takes its count.

A pointer set to `nullptr`, new in C23, points nowhere. Older code writes `NULL`. Going there is undefined behaviour; UBSan stops the program.

To the CPU, a pointer is a plain number: 8 bytes, because addresses on x86-64 are 64 bits. Its type is a promise about what lives at that number, so `*p` knows to read 4 bytes as an int.

## example
In `~/code/c`, make `pointers.c`: one int, a pointer to it, and a function that changes it from afar.

```c
#include <stdio.h>

void add(int *total, int minutes)
{
    *total += minutes;
}

int main(void)
{
    int total = 0;
    int *p = &total;
    *p = 25;
    printf("total %d, through p %d\n", total, *p);
    add(&total, 30);
    printf("after add: %d\n", total);
    printf("p takes %zu bytes, total %zu\n", sizeof p, sizeof total);
    return 0;
}
```

Build it with your gcc line, ending in `-o pointers pointers.c`, and run `./pointers`:

```output
total 25, through p 25
after add: 55
p takes 8 bytes, total 4
```

## exercise
Make `pointers.c` swap two chess ratings. Write `void swap(int *a, int *b)` that trades the two values, and call it from main on `int white = 1200, black = 1350;`. Print exactly:

```text
before: white 1200, black 1350
after: white 1350, black 1200
```

Then a puzzle. Add `int *lost = nullptr;` to main, then `printf("%d\n", *lost);`. Predict: does it build? What happens when it runs? Take the two lines out again afterwards.

```hint
Keep one value aside first: `int kept = *a; *a = *b; *b = kept;`. Call it with the addresses: `swap(&white, &black);`.
```

```answer
pointers.c:

#include <stdio.h>

void swap(int *a, int *b)
{
    int kept = *a;
    *a = *b;
    *b = kept;
}

int main(void)
{
    int white = 1200, black = 1350;
    printf("before: white %d, black %d\n", white, black);
    swap(&white, &black);
    printf("after: white %d, black %d\n", white, black);
    return 0;
}

The nullptr lines build. The run stops: UBSan says "load of null pointer of type 'int'" and names the line. Without the checkers, the kernel kills the program and bash prints "Segmentation fault".
```

## quiz
```quiz
q: Which sign gives a variable's address?
a: `&`
```

```quiz
q: How many bytes does a pointer take on this PC?
a: 8
```

```quiz
q: What is C23's pointer to nothing called?
a: `nullptr`
```

## mistakes
- Writing `int *p; *p = 25;`. p was never given an address. `-Wall` says p is used uninitialized, and `-Werror` stops the build. Point it somewhere first: `int *p = &total;`.
- Leaving out the `&`: `swap(white, black)` hands over two ints, not addresses, and gcc refuses.
- Taking `sizeof` of an array a function was given. It measures the pointer; pass the count too.

## next
Next, structs: your own types, a few fields side by side under one name.
