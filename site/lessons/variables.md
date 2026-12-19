---
id: variables
title: A name for a value
part: programming
order: 100
minutes: 14
needs: [first-print]
---
## idea
A variable is a name that holds a value. One equals sign gives it a value: the name on the left, the value on the right.

```term variable
a name that holds a value; a new value replaces the old one
```
```term value
a piece of data, such as text in quotes or a number
```
```term assignment
one equals sign: the value on its right goes into the name on its left
```

A name is made of letters, digits and underscores, and cannot start with a digit: `book`, `book_2` and `pages_left` are all fine.

After an assignment, the name stands for its value. Without quotes, `book` means the variable. With quotes, `"book"` is just the word book.

Give the name a new value, and the next `print` shows the new one. The `print` before it already happened. It does not change.

Behind the scenes, Python keeps a table of names. An assignment writes a row in it: the name, and an arrow to its value. A new value for the same name moves the arrow. The old value is thrown away once no name points at it.

## example
The book you are reading, then the next one:

```python
book = "Ulysses"
print(book)
book = "Emma"
print(book)
```
```output
Ulysses
Emma
```

The same line, `print(book)`, wrote two different words.

## exercise
Predict first: what do these three lines print?

```python
name = "Ada"
print("name")
print(name)
```

Then write a small program. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim vars.py` and press Enter, then press `i` to type. Give a variable called `name` the value `"Ada"` and print it. Below, give `name` the value `"Sam"` and print it again. Press Esc, type `:wq` and press Enter. Run it with `python3 vars.py`.

```hint
Four lines: give a value, print, give a new value, print.
```
```answer
The three lines print the word name, then Ada: quotes make the word, no quotes make the variable.

vars.py:

name = "Ada"
print(name)
name = "Sam"
print(name)

python3 vars.py prints Ada, then Sam.
```

## quiz
```quiz
q: book = "Ulysses", then book = "Emma". What does print(book) write?
a: Emma
```
```quiz
q: What does print("book") write?
a: book
```
```quiz
q: Which side of the equals sign holds the name?
a: The left.
```

## mistakes
- Quotes around the name: `print("book")` writes the word book, not the variable. Leave the quotes off to use the variable.
- Two equals signs: `book == "Ulysses"` asks whether they are equal and puts nothing in `book`. Use one `=` to give a value.
- A capital letter: `Book` and `book` are two different names, and `print(Book)` stops with a NameError. Spell the name the same way every time.

## next
Next: numbers, and the arithmetic Python does with them.
