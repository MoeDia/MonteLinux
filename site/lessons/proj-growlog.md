---
id: proj-growlog
title: Project: a log that grows
part: programming
order: 1290
minutes: 25
needs: [c-gdb]
---
## idea
Nothing new here. You build a reading log that grows on the heap, from what you know. It is split into a header and two files, and make builds it.

Build it in four pieces, and build after each one:

1. `minutes.h`: `struct log`, the address of the days, their count and the room, and three declarations.
2. `minutes.c`: `log_add` makes room with `realloc` when the log is full, then adds. `log_total` adds up the minutes. `log_free` gives the memory back.
3. `days.c`: `main` adds a fortnight of minutes, prints the count, the room and the total, then frees.
4. The Makefile: `days` from `days.o` and `minutes.o`, each object from its `.c` and the header.

The struct starts as `{0}`: no days, no room. The first `log_add` makes the first room.

The struct `l` lives on `main`'s stack. The days it points at live on the heap. `realloc` may move them to a bigger block: that is why `log_add` keeps its answer in `bigger` first. On a failure, the old block stays where it was, and `l->days` still owns it. Doubling makes few moves: 14 days cost three reallocs, not fourteen.

## example
A list of minutes on the heap that makes room as it fills: four places first, then twice as many each time.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int *days = nullptr;
    int count = 0;
    int room = 0;
    for (int m = 1; m <= 5; m++) {
        if (count == room) {
            room = room == 0 ? 4 : room * 2;
            int *bigger = realloc(days, room * sizeof(int));
            if (bigger == nullptr) {
                free(days);
                return 1;
            }
            days = bigger;
            printf("room for %d\n", room);
        }
        days[count] = m * 10;
        count++;
    }
    printf("%d days, the last %d minutes\n", count, days[count - 1]);
    free(days);
    return 0;
}
```
```output
room for 4
room for 8
5 days, the last 50 minutes
```

## exercise
First predict: you add 14 days. Room comes as 4, then twice as much each time. How much room is there at the end?

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/projects/growlog && cd ~/code/projects/growlog` and press Enter.

Pieces 1 and 2: type `nvim minutes.h` and press Enter. Write the include guard, as in the header lessons, and the struct. Then three declarations: `bool log_add(struct log *l, int minutes)`, `int log_total(const struct log *l)`, `void log_free(struct log *l)`. Then `:e minutes.c` and write the three bodies. Take `log_add`'s growing from the example; return `false` when `realloc` fails. `log_free` frees `days` and sets everything back to nothing.

Piece 3: `:e days.c`. The fortnight is 25, 30, 0, 25, 28, 30, 25, 30, 30, 0, 25, 28, 30, 30. Print a line like `14 days, room for 16`, then the total in minutes. Free before `return 0`.

Piece 4: `:e Makefile`. Save this, each recipe line starting with a Tab:

```text
CC = gcc
CFLAGS = -std=c23 -Wall -Wextra -Werror -g

days: days.o minutes.o
	$(CC) $(CFLAGS) -o days days.o minutes.o

days.o: days.c minutes.h
	$(CC) $(CFLAGS) -c days.c

minutes.o: minutes.c minutes.h
	$(CC) $(CFLAGS) -c minutes.c

clean:
	rm -f days *.o

.PHONY: clean
```

Save with `:wq`. Run `make days`, then `./days`.

Last, break it on purpose: delete the `log_free` line before `return 0`, run `make days`, then `valgrind --leak-check=full ./days`. How many bytes are lost, and which line made the block? Then put the free back.

```hint
4, then 8, then 16: each time the room is full, it doubles. 16 ints of 4 bytes each.
```

```answer
Room for 16. ./days prints:
14 days, room for 16
total 336 minutes

minutes.h:
#ifndef MINUTES_H
#define MINUTES_H

struct log {
    int *days;
    int count;
    int room;
};

bool log_add(struct log *l, int minutes);
int log_total(const struct log *l);
void log_free(struct log *l);

#endif

minutes.c:
#include <stdlib.h>
#include "minutes.h"

bool log_add(struct log *l, int minutes)
{
    if (l->count == l->room) {
        int room = l->room == 0 ? 4 : l->room * 2;
        int *bigger = realloc(l->days, room * sizeof(int));
        if (bigger == nullptr) {
            return false;
        }
        l->days = bigger;
        l->room = room;
    }
    l->days[l->count] = minutes;
    l->count++;
    return true;
}

int log_total(const struct log *l)
{
    int sum = 0;
    for (int i = 0; i < l->count; i++) {
        sum += l->days[i];
    }
    return sum;
}

void log_free(struct log *l)
{
    free(l->days);
    l->days = nullptr;
    l->count = l->room = 0;
}

days.c:
#include <stdio.h>
#include "minutes.h"

int main(void)
{
    int fortnight[] = {25, 30, 0, 25, 28, 30, 25, 30, 30, 0, 25, 28, 30, 30};
    struct log l = {0};
    for (int i = 0; i < 14; i++) {
        if (!log_add(&l, fortnight[i])) {
            log_free(&l);
            return 1;
        }
    }
    printf("%d days, room for %d\n", l.count, l.room);
    printf("total %d minutes\n", log_total(&l));
    log_free(&l);
    return 0;
}

Without log_free, valgrind reports 64 bytes in 1 blocks definitely lost: 16 ints of 4 bytes. The trace under it names realloc, called from log_add (minutes.c, the realloc line), called from main.
```

## quiz
```quiz
q: Where does struct l live, and where do its days live?
a: The struct on the stack, its days on the heap.
```
```quiz
q: Why does log_add keep realloc's answer in bigger first?
a: If realloc fails, the old block is kept and its address is not lost.
```
```quiz
q: How many reallocs do 14 days cost?
a: Three: room for 4, 8, then 16.
```

## mistakes
- `l->days = realloc(l->days, ...)`: on a failure the old address is lost, and its block leaks. Keep the answer in `bigger` first.
- Spaces in front of a recipe line: make stops with `missing separator`. Use a Tab.
- `minutes.h` missing from `days.o`'s line: change the struct, and `days.o` is not built again. List every header an object uses.

## next
Next: settings in a header, a small program whose settings live in `config.h`.
