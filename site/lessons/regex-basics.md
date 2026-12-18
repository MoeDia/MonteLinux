---
id: regex-basics
title: A pattern finds text
part: programming
order: 430
minutes: 13
needs: [cli-arguments]
---
## idea
A search box finds a fixed word. A pattern finds a shape, such as "any date".

```term regex
a pattern that describes a shape of text; \d is one digit, \w one letter, digit or _
```

Letters in a pattern match themselves. `\d` matches one digit. A count after a piece repeats it: `\d{4}` is four digits, and `\d+` is one or more. A `$` at the end means the match must end where the line ends. A dot means any one character; to match a real dot, write `\.`.

Python's `re` module does the work. `re.findall(pattern, text)` gives back every match as a list of strings. `re.sub(pattern, new, text)` replaces every match.

Write each pattern as a raw string, with an `r` before the quote. Backslashes mean something in ordinary Python strings too, and the raw string stops Python from reading them before `re` does.

```term raw string
a string with an r before the quote, r"\d": Python leaves each backslash alone
```

How it works: Python turns the pattern into a small machine. The machine walks along the text one place at a time and asks: do all the pieces fit here? The first place where they fit is a match. Then it carries on after that match, which is how `findall` finds them all.

The same patterns work in the terminal: `rg -o '\d{4}-\d{2}-\d{2}' file` prints only the matching parts of each line.

## example
A pattern for a date, then the same idea used to hide the digits. Press Super+Enter: a terminal opens. Make the folder and a file:

```bash
mkdir -p ~/code/python && cd ~/code/python
nvim hide.py
```

Type this, then save with Esc and `:wq`:

```python
import re

line = "backup on 2026-11-09"
print(re.findall(r"\d\d\d\d-\d\d-\d\d", line))
print(re.sub(r"\d", "#", line))
```

Run `python3 hide.py`:

```output
['2026-11-09']
backup on ####-##-##
```

## exercise
First predict: what does `re.findall(r"\d+", "room 12 floor 3")` give? How many items, and which?

Then, in `~/code/python`, write `dates.py`. It sets `line = "backup ran on 2026-11-09 and again on 2026-11-10"` and prints every date in it with `re.findall`, using `\d{4}` and `\d{2}`. Run `python3 dates.py`: a list of two dates.

Then change the pattern to `r"\d{4}-\d{2}"`. What do you get? Then try `r"\d{4}-\d{2}-\d{2}$"`. Which dates are left?

```hint
\d+ takes every run of digits. The line has two runs.
```

```answer
The prediction: ['12', '3']. Two items, both text, not numbers.

dates.py:

import re

line = "backup ran on 2026-11-09 and again on 2026-11-10"
print(re.findall(r"\d{4}-\d{2}-\d{2}", line))

It prints ['2026-11-09', '2026-11-10'].

The shorter pattern gives ['2026-11', '2026-11']: it matches the start of each date and stops there.

With $, the match must end at the end of the line, so only ['2026-11-10'] is left.
```

## quiz
```quiz
q: Which piece of a pattern matches one digit?
a: \d
```
```quiz
q: What does \d+ mean: one digit, or one or more?
a: One or more digits.
```
```quiz
q: Which function replaces every match?
a: re.sub
```
```quiz
q: In a pattern, what does a dot match?
a: Any one character. Write \. for a real dot.
```

## mistakes
- Writing `"\d"` without the `r`: Python prints a SyntaxWarning about an invalid escape sequence, and other escapes like `\b` silently mean something else. Always write patterns as `r"..."`.
- Forgetting that a dot means any character: `r"3.5"` also matches `345`. Write `r"3\.5"`.
- Reaching for a pattern for everything: for a fixed word, `"error" in line` is simpler and clearer. Use a pattern when you need a shape.

## next
Next: making a program print what it sees, step by step, so you can tell what it does.
