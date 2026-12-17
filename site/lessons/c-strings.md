---
id: c-strings
title: Strings: bytes that end in a zero
part: programming
order: 1190
minutes: 25
needs: [c-arrays]
---
## idea
C has no string type. A string is an array of `char`, one byte a letter, and a zero byte marks its end. `"Kyoto"` is 5 letters but 6 bytes: C adds the zero for you.

```term C string
an array of `char` that ends in a zero byte, written `'\0'`.
```

`char name[] = "Kyoto";` leaves out the size, so C counts it: 6. `%s` prints bytes until it meets the zero. `strlen` from `<string.h>` counts them the same way, and leaves the zero out.

```term strlen
counts the bytes before the zero byte. The zero itself is not counted.
```

So the zero is the only end a string has. Put `'\0'` at `name[3]` and every tool sees "Kyo", though all 6 bytes are still there. Forget the zero, and printf and strlen keep reading past the array: an out of bounds read.

`size_t` is the type `sizeof` and `strlen` give back: a count of bytes, never below zero. A loop over bytes uses it for `i`.

```term size_t
an unsigned whole-number type for sizes and counts. printf shows it with `%zu`.
```

Letters are numbers by an old agreement, ASCII: `'K'` is 75, `'a'` is 97, and a capital is 32 less than its small letter. UTF-8, the way files on this PC store text, keeps those same numbers and gives other scripts, such as Arabic, two or more bytes a letter.

## example
In `~/code/c`, make `strings.c`: a word, its bytes, and a zero put in the middle.

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    char name[] = "Kyoto";
    printf("%s: %zu letters, %zu bytes\n", name, strlen(name), sizeof name);
    printf("%d", name[0]);
    for (size_t i = 1; i < sizeof name; i++) {
        printf(" %d", name[i]);
    }
    printf("\n");
    name[3] = '\0';
    printf("%s\n", name);
    return 0;
}
```

Build it with your gcc line, ending in `-o strings strings.c`, and run `./strings`:

```output
Kyoto: 5 letters, 6 bytes
75 121 111 116 111 0
Kyo
```

## exercise
Make `strings.c` count a word's letters without `strlen`. Start with `char word[] = "Linux";` and `size_t n = 0;`, then a `while` loop that adds 1 to `n` until `word[n]` is `'\0'`. Then turn each small letter into a capital. Print exactly these two lines:

```text
Linux: 5 letters, 6 bytes
LINUX
```

Then a puzzle: change the start to `char word[5] = "Linux";`. Is there room for the zero? Build, run, and read what gcc or AddressSanitizer says. Put the old line back afterwards.

```hint
`while (word[n] != '\0') { n++; }` counts. A small letter lies between `'a'` and `'z'`: `if (word[i] >= 'a' && word[i] <= 'z') { word[i] = word[i] - 32; }`. In C, `&&` means and.
```

```answer
strings.c:

#include <stdio.h>

int main(void)
{
    char word[] = "Linux";
    size_t n = 0;
    while (word[n] != '\0') {
        n++;
    }
    printf("%s: %zu letters, %zu bytes\n", word, n, sizeof word);
    for (size_t i = 0; i < n; i++) {
        if (word[i] >= 'a' && word[i] <= 'z') {
            word[i] = word[i] - 32;
        }
    }
    printf("%s\n", word);
    return 0;
}

With char word[5], five letters fill all five bytes and the zero has no room. C allows this, so what you see depends on the gcc version (gcc --version shows it). Newer gcc warns that the initializer "truncates NUL terminator", and -Werror stops the build. Older gcc builds it; then the loop and printf read past the array, and AddressSanitizer stops the run with a stack-buffer-overflow.
```

## quiz
```quiz
q: How many bytes does `"cat"` take, the zero included?
a: 4
```

```quiz
q: Which byte ends every C string, as C writes it?
a: `'\0'`
```

```quiz
q: Which printf gap prints a string?
a: `%s`
```

## mistakes
- Writing `char word[5] = "Linux";`. There is no room for the zero. Leave the size out and let C count.
- Taking `sizeof` for the number of letters. It counts the zero too; `strlen` does not.
- Comparing strings with `==`. It compares where they are in memory, not their letters. `strcmp` from `<string.h>` compares the letters and gives 0 when they match.

## next
Next, pointers: the address of a value, kept in a variable of its own.
