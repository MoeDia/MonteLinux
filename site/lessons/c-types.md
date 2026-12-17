---
id: c-types
title: Types: how many bytes, and what they mean
part: programming
order: 1170
minutes: 25
needs: [c-first-program]
---
## idea
Memory is a long row of bytes, each a number from 0 to 255. A type tells C two things: how many bytes a value takes, and what those bytes mean.

```term byte
8 bits, one small number from 0 to 255. Memory is a row of them.
```

```term sizeof
the bytes a value takes: `sizeof day`, or `sizeof(int8_t)` for a type in brackets. printf shows it with `%zu`.
```

A `char` is one byte. `'A'` is not a letter inside: it is the number 65, and printf's `%d` shows that number. An `int` is 4 bytes on this PC: whole numbers from about minus two billion to plus two billion. In C23, `bool` is built in: `true` is 1, `false` is 0.

`int` has at least 16 bits, and each kind of PC picks the rest. When the size matters, say it. `<stdint.h>` gives fixed widths: `int32_t` is always 32 bits, `uint8_t` always 8. The u means unsigned: no minus sign, so 0 to 255.

Past its top, an unsigned type wraps round to 0: 256 does not fit in a `uint8_t`, so it keeps 0. A signed `int` must never go past its top. That is undefined behaviour, and UBSan stops the program.

```term undefined behaviour
code C gives no meaning to. The program may do anything, so it must never happen.
```

Your x86-64 processor stores the smallest byte of a number first: `int day = 116` sits in memory as 116, 0, 0, 0. The bytes alone say nothing; the type says how to read them.

## example
In `~/code/c`, make `types.c` with four types, each asked its size:

```c
#include <stdint.h>
#include <stdio.h>

int main(void)
{
    char letter = 'A';
    int day = 116;
    bool done = false;
    uint8_t level = 255;
    printf("char: %zu byte, 'A' is %d\n", sizeof letter, letter);
    printf("int: %zu bytes, day %d\n", sizeof day, day);
    printf("bool: %zu byte, done is %d\n", sizeof done, done);
    level = level + 1;
    printf("uint8_t: %zu byte, 255 + 1 is %d\n", sizeof level, level);
    return 0;
}
```

Build it with your gcc line, ending in `-o types types.c`, and run `./types`:

```output
char: 1 byte, 'A' is 65
int: 4 bytes, day 116
bool: 1 byte, done is 0
uint8_t: 1 byte, 255 + 1 is 0
```

gcc itself can tell you the sizes it uses on this PC:

```bash
gcc -dM -E - < /dev/null | grep -E "SIZEOF_(SHORT|INT|LONG)__|CHAR_BIT"
```

Look for `__SIZEOF_INT__ 4` and `__CHAR_BIT__ 8`, the bits in one byte.

## exercise
Change `types.c` so it prints the fixed widths, one line each, and nothing else:

```text
int8_t: 8 bits, -128 to 127
int16_t: 16 bits, -32768 to 32767
int32_t: 32 bits, -2147483648 to 2147483647
int64_t: 64 bits
```

Use `sizeof` times 8 for the bits. `<stdint.h>` names each limit: `INT8_MIN`, `INT8_MAX`, and so on up to 32. Each fits `%d`.

Then a puzzle. In a new file, `big.c`, include `<limits.h>` and `<stdio.h>`. In main, set `int big = INT_MAX;`, then `big = big + 1;`, and print `big`. Predict: does it build? Does it run to the end?

```hint
One line is `printf("int8_t: %zu bits, %d to %d\n", sizeof(int8_t) * 8, INT8_MIN, INT8_MAX);`. The int64_t line has no limits.
```

```answer
types.c:

#include <stdint.h>
#include <stdio.h>

int main(void)
{
    printf("int8_t: %zu bits, %d to %d\n", sizeof(int8_t) * 8, INT8_MIN, INT8_MAX);
    printf("int16_t: %zu bits, %d to %d\n", sizeof(int16_t) * 8, INT16_MIN, INT16_MAX);
    printf("int32_t: %zu bits, %d to %d\n", sizeof(int32_t) * 8, INT32_MIN, INT32_MAX);
    printf("int64_t: %zu bits\n", sizeof(int64_t) * 8);
    return 0;
}

big.c builds: gcc does not work out what big holds at each line. The run does not reach the end. UBSan stops it with "signed integer overflow" and names the line.
```

## quiz
```quiz
q: How many bytes does a `char` take?
a: 1
```

```quiz
q: What does 255 + 1 give in a `uint8_t`?
a: 0. An unsigned type wraps round.
```

```quiz
q: Which printf gap shows a `sizeof`?
a: `%zu`
```

## mistakes
- Printing `sizeof` with `%d`. It is a size, so use `%zu`. `-Wall` warns and `-Werror` stops the build.
- Thinking a `char` holds a letter. It holds a number, and `'A'` is 65.
- Counting on `int` being 4 bytes everywhere. When the size matters, use `int32_t`.
- Letting a signed `int` pass its top. That is undefined; UBSan stops it while you learn.

## next
Next, arrays: many values of one type side by side, and what lies one past the end.
