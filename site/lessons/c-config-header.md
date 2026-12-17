---
id: c-config-header
title: Settings in a header: config.h
part: programming
order: 1300
minutes: 25
needs: [c-make]
---
## idea
Most programs read their settings from a file when they start. Some small C programs do not: their settings are C, in a header called `config.h`, built into the program. To change a setting you edit config.h and build again. A group of minimal programs made this habit popular, and many small tools copy it. It keeps the program tiny, and the compiler checks every setting.

The pattern has three parts:

- `greet.c` defines the types and the work, and includes `config.h` near the top.
- `config.def.h` holds the defaults that ship with the program.
- The Makefile copies config.def.h to config.h only when config.h is missing. So your config.h is yours: a new version of the defaults never overwrites it.

config.h is a prerequisite of the program in the Makefile. Save a change there, and `make` builds again.

The settings use `#define`, the preprocessor's paste. `#define GREEN "\033[32m"` makes `GREEN` stand for that string wherever it appears; the string is the code a terminal reads as "turn green". A macro can take an argument: `LENGTH(X)` pastes `(sizeof X / sizeof X[0])`, the count of a table.

```term macro
a name `#define` gives to a piece of code. The preprocessor pastes the code wherever the name is used.
```

The greetings are a table of structs, filled with designated initializers. The program walks it and keeps the last greeting whose hour has begun, so adding a setting means adding a line, not changing code.

## example
Make a folder for the program and three files in it:

```bash
mkdir -p ~/code/c/greet && cd ~/code/c/greet
```

greet.c:

```c
#include <stdio.h>
#include <time.h>

#define GREEN "\033[32m"
#define BLUE "\033[34m"
#define PLAIN "\033[0m"
#define LENGTH(X) (sizeof X / sizeof X[0])

struct greeting {
    int from;
    const char *text;
};

#include "config.h"

int main(void)
{
    time_t now = time(nullptr);
    int hour = localtime(&now)->tm_hour;
    const char *text = greetings[0].text;
    for (size_t i = 0; i < LENGTH(greetings); i++) {
        if (hour >= greetings[i].from) {
            text = greetings[i].text;
        }
    }
    printf("%s%s, %s%s\n", color, text, name, PLAIN);
    return 0;
}
```

config.def.h:

```c
static const char *name = "friend";
static const char *color = GREEN;
static const struct greeting greetings[] = {
    {.from = 0, .text = "Good night"},
    {.from = 5, .text = "Good morning"},
    {.from = 12, .text = "Good afternoon"},
    {.from = 18, .text = "Good evening"},
};
```

Makefile (each recipe line starts with a Tab):

```text
CC = gcc
CFLAGS = -std=c23 -Wall -Wextra -Werror -g

greet: greet.c config.h
	$(CC) $(CFLAGS) -o greet greet.c

config.h:
	cp config.def.h config.h

clean:
	rm -f greet

.PHONY: clean
```

Build and run:

```bash
make
./greet
```

```output
cp config.def.h config.h
gcc -std=c23 -Wall -Wextra -Werror -g -o greet greet.c
Good evening, friend
```

The greeting, in green, depends on the hour on your clock. `time` gives the seconds since 1970, and `localtime` turns them into this PC's date and hour.

## exercise
Make the program yours, in config.h only. Put your own name in, make the colour blue, and add a last greeting, `Time to sleep`, from 22 o'clock. Then run `make` and `./greet`.

Then a puzzle. Change the name in config.def.h instead, and run `make`. Why does nothing change? What would you do to start again from the defaults?

```hint
A new line goes at the end of the table, as the table must stay in order of hours: `{.from = 22, .text = "Time to sleep"},`.
```

```answer
config.h:

static const char *name = "Sam";
static const char *color = BLUE;
static const struct greeting greetings[] = {
    {.from = 0, .text = "Good night"},
    {.from = 5, .text = "Good morning"},
    {.from = 12, .text = "Good afternoon"},
    {.from = 18, .text = "Good evening"},
    {.from = 22, .text = "Time to sleep"},
};

make sees config.h is newer than greet and builds again. After 22 o'clock ./greet prints "Time to sleep, Sam" in blue.

Changing config.def.h does nothing: greet.c includes config.h, and the config.h rule runs only when config.h is missing. To start again from the defaults, delete config.h (rm config.h) and run make: it copies the defaults again.
```

## quiz
```quiz
q: Which file do you edit to change the settings: config.def.h or config.h?
a: config.h. config.def.h holds the defaults and is copied only when config.h is missing.
```

```quiz
q: What does the preprocessor do with a macro like `GREEN`?
a: It pastes the macro's text wherever the name is used, before the compiler sees the code.
```

```quiz
q: Why does saving config.h make `make` build again?
a: config.h is a prerequisite of greet, and it is now newer than greet.
```

## mistakes
- Editing config.def.h and expecting a change. The program is built from config.h.
- Leaving out the comma at the end of a table line. gcc points at the line after it; look one line up.
- Adding a setting to config.def.h only. Your older config.h lacks it, and gcc says it is undeclared. Copy the new line into config.h too.
- Leaving config.h off the rule's prerequisites. Then a change there leaves the old program in place until `make clean`.

## next
Next, a change kept as a file: diff and patch.
