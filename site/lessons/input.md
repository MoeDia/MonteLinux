---
id: input
title: Read the user's answer
part: programming
order: 130
minutes: 13
needs: [text]
---
## idea
Until now a program knew everything before it ran. `input` lets it ask.

`input("name? ")` prints the question and waits. The user types a line and presses Enter. `input` gives back what they typed, without the Enter. Keep it in a variable, like any value.

```term input
the Python order that prints a question, waits for a typed line, and gives that line back.
```

What comes back is always a string, even when the user types digits. `"11" + 1` is an error. `int` turns a string of digits into a number. `int("11")` is 11, and now `+ 1` gives 12.

```term int
turns a string of digits into a whole number: int("11") is 11.
```

Typed keys do not go straight to the program. The terminal keeps the line until Enter, so Backspace can fix it first. Then the whole line goes to the program's input. A pipe, the `|` sign, puts another program's output there instead, so a command can answer for you.

```term pipe
a | b: what a prints becomes what b reads.
```

## example
In a terminal, go to your practice folder. The `cat` lines write a small program into `ask.py`; the last line runs it, with `printf` typing the answers:

```bash
cd ~/code/python
cat > ask.py <<'EOF'
name = input("name? ")
years = int(input("years? "))
print(f"{name} {years + 1}")
EOF
printf 'Ada\n11\n' | python3 ask.py
```

```output
name? years? Ada 12
```

The two questions run together on one line. A typed answer would end each line with its Enter. `printf`'s answers are not shown, so nothing breaks the line. Run `python3 ask.py` yourself and type the answers to see the difference.

`int` also forgives spaces around the digits: `python3 -c 'print(int(" 11 ") + 1)'` prints 12.

## exercise
First, guess. Type `python3 -c 'print(input("? ") * 2)'` and press Enter, then type 4 and Enter. Will you see 8 or 44? Then try it with `int` around the `input`.

Then, in `~/code/python`, write `tea.py`. Ask `cups? `, turn the answer into a number with `int`, and keep it in `cups`. Print `cups` times 2, then the word `spoons`, with a space between. Run it and type 3: the next line should say `6 spoons`.

Last, run it again and answer `three`, in letters. Read the last line of the error. Which order failed, and why?

```hint
input's answer is a string. A string times 2 is the string twice.
```

```answer
The guess: you see 44. "4" * 2 is the string twice. With int around the input, you see 8.

tea.py:

cups = int(input("cups? "))
print(f"{cups * 2} spoons")

python3 tea.py, then 3, prints: 6 spoons

With "three", the last line is a ValueError: invalid literal for int() with base 10: 'three'. int failed, because it can only read digits.
```

## quiz
```quiz
q: What type of value does `input` give back?
a: A string, even when the user types digits.
```

```quiz
q: What does `int("7") + 1` give?
a: 8
```

```quiz
q: Which sign sends one program's output into another's input?
a: `|`, the pipe.
```

## mistakes
- Adding to `input`'s answer without `int`. A string and a number do not add; wrap the `input` in `int` first.
- Putting `int` around a word. `int("ten")` is a ValueError; only digits turn into a number.
- Expecting a question mark or space for free. `input("cups?")` prints exactly what you give it, so leave a space at the end: `"cups? "`.

## next
Next, a program that chooses what to do by the answer.
