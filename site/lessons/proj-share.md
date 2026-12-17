---
id: proj-share
title: Project: sharing a bill
part: programming
order: 150
minutes: 15
needs: [if-else, input]
---
## idea
There is nothing new here. You build one small program from what you know: `input`, `int`, numbers, an f-string and `if` with `else`.

The program shares a bill. It asks for the bill and for the number of people. Each person pays the whole part. If something is left over, the first person adds it.

Never type the whole program, then run it. Build it in three pieces and run after each one. When a run goes wrong, the bug is in the few lines you just typed.

1. Ask the two questions and turn the answers into numbers.
2. Work out what each pays and what is left over.
3. Print the answer, with an `if` for the left over.

`//` and `%` are a pair: each share times the people, plus what is left, always gives the bill back. 3 times 3 is 9, and 1 more is 10. That is why the first person pays the share plus the left over: together, the people pay exactly the bill.

## example
Seven sweets shared between two friends:

```python
sweets = 7
friends = 2
print(sweets // friends)
print(sweets % friends)
```
```output
3
1
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim share.py`, press Enter, then `i`.

Piece 1: two lines that ask `bill? ` and `people? ` and turn each answer into a number, then `print(bill, people)`. Press Esc, type `:wq`, press Enter. Run `python3 share.py`, answer 10, then 3. It prints `10 3`.

Piece 2: open the file again. Type `Gdd` to delete the print line, then `o` for a new line. Work out `each` and `left`, and print them. Run it with 10 and 3: `3 1`.

Piece 3: swap that print for the answer: `each pays 3`, then either `1 left over: the first one adds it` or `nothing left over`. After a line that ends with a colon, Neovim indents by itself; before `else`, press Backspace until the cursor is under the `i` of `if`.

```hint
bill = int(input("bill? ")) is the first line. The test in piece 3 is if left > 0:
```
```answer
share.py:

bill = int(input("bill? "))
people = int(input("people? "))
each = bill // people
left = bill % people
print(f"each pays {each}")
if left > 0:
    print(f"{left} left over: the first one adds it")
else:
    print("nothing left over")

With 10 and 3 it prints:
each pays 3
1 left over: the first one adds it

With 9 and 3 it prints each pays 3, then nothing left over.
```

## quiz
```quiz
q: What does 10 // 3 give?
a: 3
```
```quiz
q: What does 10 % 3 give?
a: 1
```
```quiz
q: What turns the typed text "10" into the number 10?
a: int
```

## mistakes
- Forgetting `int`: `input` gives text, and `"10" // 3` stops with a TypeError. Wrap each `input` in `int(...)`.
- One `=` in the `if` line: `if left = 0:` is a SyntaxError. Use `==` to compare, or `>` as above.
- Typing the whole program before the first run: a mistake could be anywhere. Run after each piece.

## next
Next: comparisons, the questions an `if` can ask.
