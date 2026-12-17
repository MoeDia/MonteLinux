---
id: c-first-program
title: A first C program
part: programming
order: 1160
minutes: 25
needs: [bash-exit-codes]
---
## idea
Python reads your file and runs it, every time. C does not. A compiler reads the whole file first and turns it into machine code: the numbers your CPU runs. You run that new file, not the text.

```term compiler
a program that turns source text into machine code, once, before it runs.
```

```term executable
a file of machine code you can run, like `./hello`.
```

`gcc` is the C compiler on this PC. Every C program starts in `main`. `int main(void)` says main takes nothing and gives back a whole number: the exit code, 0 for went well. It is the same number `$?` shows in bash.

`int day = 115;` makes a variable. In C you say its type first, here `int`, a whole number, and a `;` ends each statement. `printf` prints. Its `%d` is a gap that the next value fills, here `day`, and `\n` ends the line. `#include <stdio.h>` brings printf in.

The gcc line in this track is long, and each word earns its place. `-std=c23` asks for modern C, the 2023 standard. `-Wall -Wextra` turn on warnings, and `-Werror` makes every warning stop the build: in C a warning is often a real bug. `-g` keeps your line numbers for the debugger. `-fsanitize=address,undefined` builds in two checkers, AddressSanitizer and UBSan, that stop the program at a memory mistake or at code C gives no meaning to, and name the line. `-fno-sanitize-recover=all` stops at the first one. `-o hello` names the program gcc makes.

On Void the checkers' libraries come in a separate package, `libsanitizer-devel`. Install it once, as the example shows.

## example
Open a terminal with `Super+Return`. Install the checkers once, make a practice folder and go into it:

```bash
sudo xbps-install libsanitizer-devel
mkdir -p ~/code/c && cd ~/code/c
nvim hello.c
```

Press `i` and type this program by hand, not pasted. Then press Esc, type `:wq` and press Enter.

```c
#include <stdio.h>

int main(void)
{
    int day = 115;
    printf("Day %d: hello from C\n", day);
    return 0;
}
```

Build it and run it. The gcc line is one line; your screen may fold it.

```bash
gcc -std=c23 -Wall -Wextra -Werror -g -fsanitize=address,undefined -fno-sanitize-recover=all -o hello hello.c
./hello
echo $?
```

```output
Day 115: hello from C
0
```

No news is good news: gcc says nothing when the build is clean.

## exercise
In `~/code/c`, add a second line under the first `printf`: `printf("I am learning C\n");`. Save, build again and run. Predict both lines before you look.

Then find the bug a friend made. They wrote `printf("Day %d: hello from C\n");` without `, day`. Make the same change in your file. Does it build? Read what gcc says, then put `, day` back and build once more.

```hint
Build again after every change. `./hello` is still the old program until gcc makes a new one. To get the long gcc line back, press Ctrl+R and type `gcc`.
```

```answer
hello.c:

#include <stdio.h>

int main(void)
{
    int day = 115;
    printf("Day %d: hello from C\n", day);
    printf("I am learning C\n");
    return 0;
}

Build and run:

gcc -std=c23 -Wall -Wextra -Werror -g -fsanitize=address,undefined -fno-sanitize-recover=all -o hello hello.c
./hello

It prints:

Day 115: hello from C
I am learning C

Without ", day" it does not build. gcc warns that %d expects a value that is not there, and that day is set but never used. -Werror turns both warnings into a stop. Without the flags it would build and print whatever number lay where day should be.
```

## quiz
```quiz
q: Which function does every C program start in?
a: `main`
```

```quiz
q: Which gcc flag turns every warning into a stop?
a: `-Werror`
```

```quiz
q: In printf, which two characters make a gap for a whole number?
a: `%d`
```

## mistakes
- Leaving out a `;`. gcc says `expected ';'`, and may name the next line, as only there does it see the gap. Look at the line above the one it names.
- Running `./hello` after a change without building again. You run the old program. Build, then run, every time.
- Writing `printf("%d\n")` with no value. Pass one value for each `%d`.
- Building with `-fsanitize` before `libsanitizer-devel` is installed. The link fails with an error about `libasan` or `libubsan`. Install the package, then build again.

## next
Next, types: how many bytes a value takes, and what those bytes mean.
