---
id: scope
title: A name lives in a place
part: programming
order: 270
minutes: 12
needs: [return-values]
---
## idea
In the example, the function counted to 3, and the `total` at the top still holds 100. They are two names that happen to share a spelling.

```term scope
the part of a program where a name can be used
```
```term local name
a name made inside a function; it lives only while that call runs, then it is gone
```
```term global name
a name made at the top level of a file, outside every function; the whole file can read it
```

`total = 0` inside `count_books` makes a new local name. It does not touch the global one.

Each call gets its own fresh table of names. A name is looked up in the call's table first. If it is not there, Python looks in the file's global table. When the call returns, its table is thrown away, with every local name in it. A parameter is a local name too.

So two functions can both use `total`, or `book`, and never disturb each other. Each call starts with fresh local names.

A function can read a global name. But a function that changes names outside itself is hard to follow. The clean way out of a function is `return`.

## example
Two names called `total`: one at the top of the file, one inside a function.

```python
total = 100

def count_books():
    total = 0
    for book in ["Ulysses", "Kokoro", "Emma"]:
        total = total + 1
    return total

print(count_books())
print(total)
```
```output
3
100
```

## exercise
Predict first: this file runs. What are its two lines?

```python
name = "Aiko"

def greet():
    name = "Ren"
    print(name)

greet()
print(name)
```

Then check. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim greet.py`, press Enter, then `i`, and type the file. Press Esc, type `:wq`, press Enter, and run `python3 greet.py`.

Last, add `print(book)` at the bottom of the example file and run it. The loop made `book`; why does Python not know it?

```hint
Inside greet, name = "Ren" makes a new local name. Which name does the last line read?
```
```answer
It prints Ren, then Aiko. Inside greet, name = "Ren" is a new local name; the last line reads the global one, which still holds "Aiko".

print(book) at the bottom stops with NameError: name 'book' is not defined. book was a local name of count_books, thrown away when the call ended.
```

## quiz
```quiz
q: A name made inside a function: local or global?
a: Local.
```
```quiz
q: A global total holds 100. A function sets total = 0. What does the global total hold after the call?
a: 100
```
```quiz
q: What is the clean way to get a value out of a function?
a: return
```

## mistakes
- Expecting a name made in a function to exist after it: you get a NameError. Return the value and keep it in a name.
- Thinking `total = 0` inside a function resets the global `total`: it makes a new local one. Return the new value instead.
- Reading a local name from another function: each call has its own names. Pass the value in as an argument.

## next
Next: a small project that prints a table of temperatures with the tools you have.
