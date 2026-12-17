---
id: debugging-tools
title: The debugger is a door into the program
part: programming
order: 460
minutes: 15
needs: [debugging-bisect]
---
## idea
A print shows only what you thought to ask for. A debugger lets you stop the program and ask anything.

```term debugger
a program that runs another, stops it where you say, and shows its variables.
```

Python's own debugger is called pdb, and it comes with Python. Write `breakpoint()` on its own line where you want to stop.

```term breakpoint
a place where the debugger stops the program so you can look around.
```

The program stops there and shows `(Pdb)`, the debugger's prompt. Four commands do most of the work:

```keys
p total    print a value; any Python expression works, such as p m, total
n          run the next line
c          continue to the next stop, or to the end
q          quit the program
```

pdb can also run a whole program from its first line: `python3 -m pdb week.py`. Then `l` lists the lines around you, and `b 4` sets a breakpoint at line 4 without changing the file. C programs have their own debugger, gdb, which works the same way and comes later in the C lessons.

When you are done, take every `breakpoint()` out of the file. Left in, it stops the program for anyone who runs it.

## example
In `~/code/python`, the minutes you read this week, added up. You expect 80. Save this as `week.py`:

```python
minutes = [25, 40, 15]
for m in minutes:
    total = 0
    total = total + m
    breakpoint()
print(total)
```

Run `python3 week.py`. At each `(Pdb)` prompt, type `p m, total`, then `c`:

```output
> /home/you/code/python/week.py(5)<module>()
-> breakpoint()
(Pdb) p m, total
(25, 25)
(Pdb) c
> /home/you/code/python/week.py(5)<module>()
-> breakpoint()
(Pdb) p m, total
(40, 40)
```

The pairs read (25, 25), then (40, 40). `total` never grows: line 3 sets it back to 0 every round. It belongs above the loop. Type `q` to quit.

## exercise
First, guess what you will see if you run `python3 -c 'x = 5; breakpoint(); print(x)'`, then type `p x * 2` and `c` at the `(Pdb)` prompt. Try it.

Then type the example into `week.py` and step through it with `p m, total` and `c`, as above. Quit with `q`. Fix the program: move `total = 0` above the loop and remove `breakpoint()`. Run it again.

Last, think it through. Put `breakpoint()` back at the end of the loop in your fixed `week.py`, and type `c` at every stop. How many times does the program stop, and what is `total` at the last stop?

```hint
`p` works on any Python calculation, not only a name. For the last one, count the rounds of the loop.
```

```answer
The first try shows 10 after p x * 2, then the program's own 5 after c.

week.py, fixed:

minutes = [25, 40, 15]
total = 0
for m in minutes:
    total = total + m
print(total)

It prints 80. total = 0 now runs once, before the loop, and every round adds to it.

The last one: 3 stops, one a round, and total is 80 at the last stop.
```

## quiz
```quiz
q: Which one-letter pdb command runs the program on to the next stop?
a: `c`
```

```quiz
q: Which line do you write where the program should stop?
a: `breakpoint()`
```

```quiz
q: Which pdb command prints the value of `total`?
a: `p total`
```

## mistakes
- Leaving `breakpoint()` in the file. The program then stops on every run, for everyone. Remove it once the bug is found.
- Asking `p` for a name before its line has run. pdb answers with a `NameError`. Step on with `n` first.
- Typing `n` again and again through a long loop. Use `c` to jump to the next stop instead.

## next
Next, all the debugging habits together, on two new bugs.
