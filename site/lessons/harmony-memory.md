---
id: harmony-memory
title: Harmony, memory side by side
part: projects
order: 50
minutes: 20
needs: [harmony-c-abi]
---
## idea
Every program asks the system for memory. The question in every language is the same: who gives it back, and when?

```term free
to hand memory back so it can be used again; freeing the same memory twice is a bug
```

```term leak
memory nobody can reach and nobody freed: it stays taken until the program ends
```

```term owner
the one name that holds a value in Rust; when the owner goes away, the value is freed
```

```term collector
a garbage collector: a part of a language's runtime that finds memory nobody can reach and frees it
```

Four answers:

- **C: you.** `malloc` takes, `free` gives back, and nothing keeps count. Forget `free` and you leak. Free twice, or use the memory after, and anything may happen.
- **Rust: the compiler.** Each value has one owner. When the owner goes away, the value is freed, at a place decided while compiling. Hand the value on, and the old name is dead: a move.
- **Python: the runtime, by counting.** Every object knows how many names hold it. At zero it is freed at once. A collector also runs now and then, for circles of objects that hold each other.
- **Lua: the runtime, by tracing.** Its collector starts from the names still in use and frees what it cannot reach.

The price: C is fast and trusts you. Rust is as fast, and its compiler argues with you first. Python and Lua never argue, but spend time and memory on the bookkeeping.

When memory crosses the C ABI, say the rule out loud: whoever made it frees it, with that same library's free.

## example
Python frees an object the moment the last name lets go. Save this as `~/code/harmony/pet.py`:

```python
class Pet:
    def __del__(self):
        print("freed")

a = Pet()
b = a
del a
print("one name left")
del b
print("end")
```

```bash
python3 ~/code/harmony/pet.py
```

```output
one name left
freed
end
```

`__del__` runs when Python frees the object: after the second `del`, not the first.

## exercise
Write C that gives back what it took, then a copy that leaks, and let valgrind find the leak.

In `~/code/harmony`, type `nvim own.c` and write:

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void)
{
    char *s = strdup("hi");
    puts(s);
    free(s);
    return 0;
}
```

`strdup` allocates a copy of a string with `malloc`. Build and check it: `gcc -g -o own own.c` and `valgrind --leak-check=full ./own`. Then type `cp own.c leak.c`, delete the `free(s);` line in `leak.c`, and build and check it the same way as `leak`. Which function took the bytes nobody freed, and on which line was it called? Who would have caught the same slip in Rust, or in Python?

```hint
Read valgrind's lines under "definitely lost". -g is what lets it name the line.
```

```answer
For own, valgrind prints hi and says all heap blocks were freed: no leaks are possible.
For leak, it reports 3 bytes in 1 blocks definitely lost, taken by malloc inside strdup, called from main at leak.c:7.
Rust has no free to forget: the compiler frees the string when its owner goes away. Python frees it when its count reaches zero, while the program runs.
```

## quiz
```quiz
q: Who frees memory in Rust?
a: The compiler arranges it: the value is freed when its owner goes away.
```

```quiz
q: How does Python know an object can be freed?
a: Its count of names reaches zero.
```

```quiz
q: What finds unreachable memory in Lua?
a: The garbage collector.
```

## mistakes
- Forgetting `free` in C: the program grows as long as it runs. Pair every `malloc` with one `free`, and check with valgrind.
- Freeing twice, or using a pointer after `free`: the program may crash, or worse, seem to work. Set the pointer to `NULL` after freeing.
- Giving C's `free` memory that another library made: it frees the wrong way. Use that library's own free function.

## next
Next, programs as services: a program that stays up and answers others.
