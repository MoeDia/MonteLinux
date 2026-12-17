---
id: numbers
title: Numbers share work by a rule
part: programming
order: 110
minutes: 14
needs: [variables]
---
## idea
A number has no quotes. Python does arithmetic with signs: `+` adds, `-` takes away, `*` multiplies, `/` divides.

```term operator
a sign that does arithmetic, such as + or //
```
```term integer
a whole number, written without quotes or a point, such as 7
```
```term float
a number with a decimal point, such as 3.5
```

Two more signs share things out. `//` gives the whole part of a division. `%` gives what is left over. Seven shared between two is 3 whole, with 1 left over. So `7 // 2` is 3, and `7 % 2` is 1.

```term remainder
what is left over after sharing out the whole parts
```

A number in a variable works the same as a number typed in place.

Python follows the school rule for order: `*`, `/`, `//` and `%` come before `+` and `-`, and brackets come first of all. So `2 + 3 * 4` is 14, and `(2 + 3) * 4` is 20.

Python's integers grow as large as needed, so 2 multiplied by itself 100 times still fits. `divmod(17, 5)` does one division and gives both answers at once: `(3, 2)`.

## example
Seven sweets, shared between two:

```python
sweets = 7
print(sweets // 2)
print(sweets % 2)
print(sweets / 2)
```
```output
3
1
3.5
```

Each gets 3 whole sweets, 1 is left over, and halving exactly gives 3.5.

## exercise
Predict first: what do `10 // 3` and `10 % 3` give? Press Super+Enter: a terminal opens. Check with this line (the comma prints both answers on one line):

```bash
python3 -c 'print(10 // 3, 10 % 3)'
```

Then type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim sharing.py`, press Enter, then `i`. Put 17 in a variable called `sweets` and 5 in a variable called `friends`. Print how many sweets each friend gets. On the next line, print how many are left over. Press Esc, type `:wq` and press Enter. Run `python3 sharing.py`. Then predict what the two lines would be if `sweets` were 20, change it, and run it again.

```hint
Use the variables, not the numbers: the share is the whole part, the leftover is the remainder.
```
```answer
10 // 3 is 3 and 10 % 3 is 1, so the line prints 3 1.

sharing.py:

sweets = 17
friends = 5
print(sweets // friends)
print(sweets % friends)

It prints 3, then 2. With 20 sweets it prints 4, then 0.
```

## quiz
```quiz
q: What does print(9 // 4) write?
a: 2
```
```quiz
q: What does print(9 % 4) write?
a: 1
```
```quiz
q: What does print(9 / 4) write?
a: 2.25
```

## mistakes
- Quotes around a number: `"7" + "2"` is `"72"`, two texts joined, not 9. Leave numbers without quotes.
- One slash where two were meant: `17 / 5` is 3.4, not 3. Use `//` for the whole part.

## next
Next: text in Python, and what you can do with it.
