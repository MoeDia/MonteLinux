---
id: c-arrays
title: Arrays: side by side, and one past the end
part: programming
order: 1180
minutes: 25
needs: [c-types]
---
## idea
An array is many values of one type, side by side in memory. `int scores[5]` asks for 5 ints in a row: 5 times 4, so 20 bytes. Its size is fixed once it is made.

```term array
values of one type side by side in memory, each reached by its number, like `scores[0]`.
```

```term array index
the number in the brackets: how many values from the start.
```

The index counts from the start, so the first is `scores[0]` and the last is `scores[4]`. There is no `scores[5]`. `sizeof scores` is the whole array's bytes; divided by one value's bytes, it gives the count.

A `for` loop has three parts: `for (start; test; step)`. The example starts `i` at 0, runs while `i < 5`, and `i++` adds 1 to `i` after each turn.

`scores[i]` is plain arithmetic: the address of `scores[0]` plus `i` times 4. Nothing checks `i`. A Python list knows its length and stops you at the end. A C array does not: `scores[5]` reads whatever lies in the next 4 bytes. That is undefined behaviour, and one of the commonest security holes there are.

```term out of bounds
an index before the start or past the end of an array. Undefined in C.
```

Your gcc line catches it while you learn. AddressSanitizer guards each array with poisoned bytes around it, a red zone; touch one and the program stops. UBSan checks indexes it can see the size of.

## example
In `~/code/c`, make `arrays.c`: five scores in one array, added up in a loop.

```c
#include <stdio.h>

int main(void)
{
    int scores[5] = {3, 1, 4, 1, 5};
    int total = 0;
    for (int i = 0; i < 5; i++) {
        total += scores[i];
    }
    printf("first %d, last %d\n", scores[0], scores[4]);
    printf("%zu scores in %zu bytes, total %d\n",
           sizeof scores / sizeof scores[0], sizeof scores, total);
    return 0;
}
```

Build it with your gcc line, ending in `-o arrays arrays.c`, and run `./arrays`:

```output
first 3, last 5
5 scores in 20 bytes, total 14
```

## exercise
Make `arrays.c` hold a week of practice: `int minutes[7] = {25, 30, 0, 25, 28, 30, 25};`. Print the total, then the best day, numbered from 1, and only these two lines:

```text
total 163 minutes
best day 2: 30 minutes
```

Two days have 30; keep the first.

Then a puzzle. Copy the example into `past.c`, but write `i <= 5` in the loop. Predict: does it build? What happens when it runs?

```hint
Keep the best index in `int best = 0;`. In the loop: `if (minutes[i] > minutes[best]) { best = i; }`. Print `best + 1`.
```

```answer
arrays.c:

#include <stdio.h>

int main(void)
{
    int minutes[7] = {25, 30, 0, 25, 28, 30, 25};
    int total = 0;
    int best = 0;
    for (int i = 0; i < 7; i++) {
        total += minutes[i];
        if (minutes[i] > minutes[best]) {
            best = i;
        }
    }
    printf("total %d minutes\n", total);
    printf("best day %d: %d minutes\n", best + 1, minutes[best]);
    return 0;
}

The > (not >=) keeps the first of two equal days.

past.c builds. The run stops: UBSan says "index 5 out of bounds for type 'int [5]'" and names the line. Without -fsanitize it would run and quietly add whatever lies past the end.
```

## quiz
```quiz
q: In `int scores[5]`, what is the last index?
a: 4
```

```quiz
q: How many bytes does `int scores[5]` take?
a: 20: five ints of 4 bytes.
```

```quiz
q: What are AddressSanitizer's guard bytes around an array called?
a: A red zone.
```

## mistakes
- Using `scores[5]` in a 5-long array. The last one is `scores[4]`.
- Writing `i <= 5` in the loop. That is one turn too many; write `i < 5`.
- Taking `sizeof` of an array that was handed to a function. There it gives the size of an address, 8, not the array's. Pass the count along with the array.

## next
Next, strings: text in C is an array of bytes that ends in a zero byte.
