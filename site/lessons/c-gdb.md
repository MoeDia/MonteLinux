---
id: c-gdb
title: gdb: stop a program and look inside
part: programming
order: 1280
minutes: 25
needs: [c-make]
---
## idea
printf shows what you thought to print. A debugger shows everything, while the program runs: it stops it at a line, and you look.

```term debugger
a program that runs another, stops it where you say, and shows its variables.
```

gdb is the debugger on Linux. Your `-g` put the map it needs into the program: which line is at which address, and which name is which variable. Its commands:

```keys
break longest  stop when the function longest starts
break 17  stop before line 17 runs
run  start the program; run again starts over
continue  run on to the next stop
next  run one line, without going into a call
step  run one line, going into a call
print now  show one variable
info locals  show all of this function's variables
bt  the backtrace: who called whom
quit  leave gdb
```

```term breakpoint
a place where the debugger stops the program before that line runs.
```

```term backtrace
the list of calls waiting on the stack, newest first: the one you are in, and who called it.
```

The line gdb shows has not run yet; it runs on your next `next`. In a backtrace, `#0` is the call you are in, `#1` the one that called it.

AddressSanitizer's leak check cannot work under a debugger and would stop the program at its end. So start gdb with it off: `ASAN_OPTIONS=detect_leaks=0 gdb ./streak`. If gdb asks a question as it starts, such as whether to enable debuginfod, type `n` and Enter.

gdb does not run your program slowly, line by line. It runs at full speed with a trap set: at the breakpoint's address it writes one instruction, `int3`, that hands control back to gdb.

## example
In `~/code/c`, make `streak.c`. It finds the longest streak of days played in a week: 1 is a day you played, 0 a day you did not.

```c
#include <stdio.h>

int longest(const int *played, int days)
{
    int best = 0;
    int now = 0;
    for (int d = 0; d < days; d++) {
        if (played[d]) {
            now++;
            if (now > best) {
                best = now;
            }
        } else {
            now = 0;
        }
    }
    return best;
}

int main(void)
{
    int week[] = {1, 1, 0, 1, 1, 1, 0};
    printf("longest streak %d\n", longest(week, 7));
    return 0;
}
```

With the Makefile from the last lesson in the same folder, `make streak` builds it with your flags. Then open it in gdb and type the commands after `(gdb)`:

```bash
make streak
ASAN_OPTIONS=detect_leaks=0 gdb ./streak
```

```text
(gdb) break longest
(gdb) run
(gdb) next
(gdb) next
(gdb) next
(gdb) info locals
(gdb) bt
```

After the last two, gdb shows something like this. The addresses differ on your PC:

```output
d = 0
best = 0
now = 0
#0  longest (played=0x7ffd5a3c1e40, days=7) at streak.c:8
#1  0x0000555555555ab1 in main () at streak.c:23
```

Type `continue` to run to the end, then `quit`.

## exercise
Type this copy into `week.c`. Its week ends on a streak, and it prints `longest streak 2`, which is wrong.

```c
#include <stdio.h>

int longest(const int *played, int days)
{
    int best = 0;
    int now = 0;
    for (int d = 0; d < days; d++) {
        if (played[d]) {
            now++;
        } else {
            if (now > best) {
                best = now;
            }
            now = 0;
        }
    }
    return best;
}

int main(void)
{
    int week[] = {1, 1, 0, 1, 1, 1, 1};
    printf("longest streak %d\n", longest(week, 7));
    return 0;
}
```

Build it with `make week` and open it in gdb as in the example. Set `break 17`, the return line, then `run`, `print now` and `print best`. Find why, fix it, and make it print:

```text
longest streak 4
```

When you quit a program that is still stopped, gdb asks `Quit anyway?`: type `y` and Enter.

```hint
At line 17, `print now` gives 4 and `print best` gives 2. Which branch compares now with best, and does it run after the last day?
```

```answer
best is only updated on a missed day, and this week ends on a played one, so the last streak is never compared. Compare in the played branch, right after now++, as streak.c does:

        if (played[d]) {
            now++;
            if (now > best) {
                best = now;
            }
        } else {
            now = 0;
        }

Then make week and ./week print: longest streak 4
```

## quiz
```quiz
q: Which two-letter gdb command shows the calls on the stack?
a: `bt`
```

```quiz
q: Which gdb command runs one line without going into a call?
a: `next`
```

```quiz
q: When gdb shows a line, has that line run yet?
a: No. It runs on your next `next` or `step`.
```

## mistakes
- Debugging a program built without `-g`. gdb finds no line numbers and no variable names. Build with the track's flags.
- Reading the shown line as done. It has not run yet.
- Typing `run` to go on. It starts over from the beginning; `continue` goes on.
- Forgetting `ASAN_OPTIONS=detect_leaks=0`. As the program ends, the leak check stops it with a fatal error.

## next
Next, settings in a header: a small program whose settings are C, in config.h.
