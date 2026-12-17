---
id: c-structs
title: Structs: your own types, fields side by side
part: programming
order: 1210
minutes: 25
needs: [c-pointers]
---
## idea
An array holds many values of one type. A struct holds a few values of different types, under one name. `struct session` in the example is a new type: 8 bytes of name, then an int.

```term struct
a type you make: named fields of any types, kept side by side.
```

```term field
one named value inside a struct, like `app` or `minutes`.
```

Braces with dots fill a struct by name: `{.app = "chess", .minutes = 25}`. Fields you leave out start at zero. A dot reads a field: `week[0].minutes`.

```term designated initializer
a value given by its field's name, as `{.minutes = 25}`, in any order. The rest start at zero.
```

Hand a function a struct and it gets a copy, as with an int. So `add` takes a pointer, `&week[1]`. Through a pointer, a field is reached with an arrow: `s->minutes` is short for `(*s).minutes`.

Python's classes bundle fields with methods. A C struct is only the bytes; the functions that work on it live beside it and take a pointer to it. Larger C programs are built exactly this way.

The fields lie in memory in the order you wrote them. Each basic type likes to start at an address that divides by its size: an int at a multiple of 4. So the compiler adds empty bytes where needed, called padding. `struct session` needs none: 8 bytes of name end where an int may start.

```term padding
empty bytes the compiler puts between fields so each one starts where its type needs.
```

## example
In `~/code/c`, make `structs.c`: a type of your own, an array of it, and a function that changes one.

```c
#include <stdio.h>

struct session {
    char app[8];
    int minutes;
};

void add(struct session *s, int minutes)
{
    s->minutes += minutes;
}

int main(void)
{
    struct session week[] = {
        {.app = "chess", .minutes = 25},
        {.app = "typing", .minutes = 15},
    };
    add(&week[1], 10);
    for (size_t i = 0; i < sizeof week / sizeof week[0]; i++) {
        printf("%s %d min\n", week[i].app, week[i].minutes);
    }
    printf("one session: %zu bytes\n", sizeof week[0]);
    return 0;
}
```

Build it with your gcc line, ending in `-o structs structs.c`, and run `./structs`:

```output
chess 25 min
typing 25 min
one session: 12 bytes
```

## exercise
Make `structs.c` score a game. Make `struct player` with `char name[16]` and `int rating`. Write `void play(struct player *winner, struct player *loser)` that moves 8 points from loser to winner. Start a player called `you` at 1200 and one called `bot` at 1100. Let `you` win, and print exactly:

```text
you 1208
bot 1092
```

Then a puzzle. In a new file, `pad.c`, make `struct pad { char c; int n; };` and print its `sizeof`. 1 byte plus 4 is 5: what does it really print? To see where gcc adds padding, build it with `gcc -std=c23 -Wpadded -c pad.c`.

```hint
Make them in main: `struct player me = {.name = "you", .rating = 1200};`, then a second one for bot. In play: `winner->rating += 8;` and `loser->rating -= 8;`. Call it as `play(&me, &bot);`.
```

```answer
structs.c:

#include <stdio.h>

struct player {
    char name[16];
    int rating;
};

void play(struct player *winner, struct player *loser)
{
    winner->rating += 8;
    loser->rating -= 8;
}

int main(void)
{
    struct player me = {.name = "you", .rating = 1200};
    struct player bot = {.name = "bot", .rating = 1100};
    play(&me, &bot);
    printf("%s %d\n", me.name, me.rating);
    printf("%s %d\n", bot.name, bot.rating);
    return 0;
}

pad.c prints 8. The int must start at an address that divides by 4, so the compiler puts 3 empty bytes after c. -Wpadded names it: "padding struct to align 'n'".
```

## quiz
```quiz
q: Which sign reaches a field through a pointer?
a: `->`
```

```quiz
q: What are the empty bytes between fields called?
a: Padding.
```

```quiz
q: How many bytes does `struct { char c; int n; }` take on this PC?
a: 8: one byte, three of padding, four for the int.
```

## mistakes
- Writing `s.minutes` on a pointer. A pointer needs `s->minutes`.
- Handing a struct over without `&`. The function changes its own copy, and yours stays the same.
- Putting an 8-letter name into `char app[8]`. There is no room for the zero; make the array longer.

## next
Next, the stack and the heap: where your variables live, and for how long.
