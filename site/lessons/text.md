---
id: text
title: Text is a value too
part: programming
order: 120
minutes: 13
needs: [numbers]
---
## idea
A string is a value, the same as a number. A variable can hold it, and Python has tools for it.

```term string
text in quotes, such as "moon"; Python's word for text
```

`len` counts the characters in a string: `"moon"` has 4. A method is a tool that belongs to a value. You write it after a dot. `word.upper()` gives the same letters, made capital.

```term method
a tool that belongs to a value, written after it with a dot: word.upper()
```

`+` joins two strings into one: `"moon" + "light"` is `"moonlight"`. But a string and a number do not join. `"desk " + 3` is an error. `str(3)` turns the number into the text `"3"` first.

The easiest way to build a sentence is an f-string. Put an `f` before the first quote. Anything inside curly braces is worked out, and its value goes in its place.

```term f-string
a string with f before its quote; each {name} inside is replaced by its value
```

A string never changes. `upper` does not change `word`: it makes a new string. Each character has a place number counted from 0, so `word[0]` is the first letter and `word[-1]` the last.

## example
One word, four things done with it:

```python
word = "moon"
print(len(word))
print(word.upper())
print(word + "light")
print(f"{word} on desk {2 + 1}")
```
```output
4
MOON
moonlight
moon on desk 3
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim say.py`, press Enter, then `i`. Make two variables: `word` holding `"moon"` and `count` holding the number 3. Print `word` in capital letters. On the next line, print `3 moon` with an f-string. On a third line, print the length of `word`. Press Esc, type `:wq` and press Enter. Run `python3 say.py`.

Then predict what `print("moon" + 3)` does, run it with `python3 -c`, and read the last line of the error.

```hint
A method goes after the value and a dot. An f-string needs both the f and the curly braces.
```
```answer
say.py:

word = "moon"
count = 3
print(word.upper())
print(f"{count} {word}")
print(len(word))

It prints MOON, then 3 moon, then 4.

"moon" + 3 stops with a TypeError: can only concatenate str (not "int") to str. Both "moon" + str(3) and f"moon{3}" print moon3.
```

## quiz
```quiz
q: What does print(len("sakura")) write?
a: 6
```
```quiz
q: What does print("ab" + "cd") write?
a: abcd
```
```quiz
q: What does print("sun".upper()) write?
a: SUN
```

## mistakes
- Joining a number to a string with `+`: Python stops with a TypeError. Use `str(3)` or an f-string.
- Forgetting the `f`: `"{word}"` prints the braces and the name, not the value. Put `f` before the first quote.
- Leaving out the brackets: `print(word.upper)` shows the method itself, not capitals. Write `word.upper()`.

## next
Next: a program that asks a question and reads the answer.
