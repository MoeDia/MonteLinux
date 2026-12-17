---
id: proj-cshelf
title: Project: the shelf in C
part: programming
order: 1220
minutes: 25
needs: [c-structs]
---
## idea
Nothing new here. You build your shelf in C from what you know. A struct is a book, and an array holds three. Functions take pointers, and a string is walked to its zero byte.

Build it in four pieces, and build and run after each one:

1. The type: `struct book`, a title of 16 chars, its pages, and the pages read.
2. The shelf: an array of three books, each with designated initializers.
3. The change: `read_pages(struct book *b, int n)` adds pages, but never past the last page.
4. The answers: each book's percent, then the longest title and its letters, counted by a function that walks to `'\0'`.

In `printf`, `%%` prints one percent sign.

The shelf is one block of memory: three books side by side, 24 bytes each. Each book is 16 bytes of title, then two ints of 4 bytes. `&shelf[2]` is the address of the third book, 48 bytes from the start. `read_pages` gets that address, so `b->read` changes the book in the array, not a copy of it.

## example
One book as a struct, changed through a pointer, then printed:

```c
#include <stdio.h>

struct book {
    char title[16];
    int pages;
    int read;
};

void read_pages(struct book *b, int n)
{
    b->read += n;
}

int main(void)
{
    struct book kokoro = {.title = "Kokoro", .pages = 248, .read = 100};
    read_pages(&kokoro, 24);
    printf("%s: %d of %d, %d %%\n", kokoro.title, kokoro.read, kokoro.pages, kokoro.read * 100 / kokoro.pages);
    return 0;
}
```
```output
Kokoro: 124 of 248, 50 %
```

## exercise
First predict: Spring Snow has 175 pages, and you read 200 of them at once. Without the check in `read_pages`, what percent would it print?

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/c && cd ~/code/c` and press Enter. Type `nvim reading.c`, press Enter, then `i`.

Pieces 1 and 2: copy the example's struct. In `main`, make `struct book shelf[3]`: Kokoro 248 pages, 124 read; Musashi 970 pages, 97 read; Spring Snow 175 pages, 0 read.

Piece 3: in `read_pages`, after the `+=`, add an `if`: when `b->read` is more than `b->pages`, set it to `b->pages`. In `main`, read 97 pages of `shelf[1]` and 200 of `shelf[2]`, passing their addresses with `&`.

Piece 4: write `int letters(const char *s)`, which counts until `s[n]` is `'\0'`. Loop over the shelf: print each title and its percent, and keep the index of the longest title. Print a last line like `longest title: Spring Snow, 11 letters`. Save with Esc and `:wq`, then build and run:

```bash
gcc -std=c23 -Wall -Wextra -Werror -g -o reading reading.c && ./reading
```

```hint
A string needs one byte more than its letters: the zero byte at the end. 16 is room for 15 letters.
```

```answer
Without the check: 114 %.

#include <stdio.h>

struct book {
    char title[16];
    int pages;
    int read;
};

void read_pages(struct book *b, int n)
{
    b->read += n;
    if (b->read > b->pages) {
        b->read = b->pages;
    }
}

int letters(const char *s)
{
    int n = 0;
    while (s[n] != '\0') {
        n++;
    }
    return n;
}

int main(void)
{
    struct book shelf[3] = {
        {.title = "Kokoro", .pages = 248, .read = 124},
        {.title = "Musashi", .pages = 970, .read = 97},
        {.title = "Spring Snow", .pages = 175, .read = 0},
    };
    read_pages(&shelf[1], 97);
    read_pages(&shelf[2], 200);
    int longest = 0;
    for (int i = 0; i < 3; i++) {
        printf("%s: %d %%\n", shelf[i].title, shelf[i].read * 100 / shelf[i].pages);
        if (letters(shelf[i].title) > letters(shelf[longest].title)) {
            longest = i;
        }
    }
    printf("longest title: %s, %d letters\n", shelf[longest].title, letters(shelf[longest].title));
    return 0;
}

It prints:
Kokoro: 50 %
Musashi: 20 %
Spring Snow: 100 %
longest title: Spring Snow, 11 letters
```

## quiz
```quiz
q: How many bytes does a string of 11 letters need?
a: 12: one more for the zero byte.
```
```quiz
q: Which sign gives the address of shelf[2]?
a: &
```
```quiz
q: What does %% print in printf?
a: One percent sign.
```

## mistakes
- Passing `shelf[1]` in place of `&shelf[1]`: gcc refuses, because a book is not the address of a book. Pass the address.
- A title array exactly as long as its letters: there is no room for the zero byte, and `letters` walks past the end. Give every string one byte more.
- One `%` before the newline in `printf`'s text: with `-Wall -Werror` gcc refuses it as an unknown conversion. Write `%%`.

## next
Next: the stack and the heap: where your variables live, and for how long.
