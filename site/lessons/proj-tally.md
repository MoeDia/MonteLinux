---
id: proj-tally
title: Project: counting votes
part: programming
order: 210
minutes: 15
needs: [dictionaries]
---
## idea
There is nothing new here. You build one small program from tools you have: a list, a loop, a dictionary, a comparison and a running value.

The program counts votes. A list holds what each person chose. A dictionary counts each choice. A last loop finds the winner.

Never type the whole program, then run it. Build it in three pieces and run after each one.

1. The list of votes, and an empty dictionary.
2. The counting loop: `counts.get(vote, 0) + 1` adds one for each vote.
3. The winner: loop over `counts.items()`, and keep the biggest number with an `if`.

The winner loop is a running value, like a total, but it keeps the biggest instead of the sum. `top` remembers the best number so far, `best` remembers whose it was. Each turn, one comparison decides whether to replace them.

```term running value
a variable made before a loop that each turn of the loop updates, such as a total or the biggest so far
```

## example
Count the letters of a short word:

```python
counts = {}
for letter in "tea":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```
```output
{'t': 1, 'e': 1, 'a': 1}
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim tally.py`, press Enter, then `i`.

Piece 1: `votes = ["tea", "milk", "tea", "juice", "tea", "milk"]`, then `counts = {}`, then `print(votes)`. Press Esc, type `:wq`, press Enter. Run `python3 tally.py`: it prints the list.

Piece 2: open the file again, type `Gdd` to delete the print line, then `o`. Write the counting loop, then `print(counts)` at the left edge. Run it: `{'tea': 3, 'milk': 2, 'juice': 1}`.

Piece 3: swap that print for the winner. Start with `best = ""` and `top = 0`. Loop over `counts.items()`, print each name and number, and keep the bigger number with an `if`. Last, print `winner: tea`.

Then predict: if two choices tie for the most, which one wins with `n > top`?

```hint
Inside the loop, the if is n > top: and under it top = n and best = name. The last line, at the left edge, is print("winner:", best).
```
```answer
tally.py:

votes = ["tea", "milk", "tea", "juice", "tea", "milk"]
counts = {}
for vote in votes:
    counts[vote] = counts.get(vote, 0) + 1
best = ""
top = 0
for name, n in counts.items():
    print(name, n)
    if n > top:
        top = n
        best = name
print("winner:", best)

It prints:
tea 3
milk 2
juice 1
winner: tea

With a tie, the first one that reached the number stays the winner: n > top is false for the second. With >= the last one wins.
```

## quiz
```quiz
q: What does counts.get("tea", 0) give when "tea" is not in counts?
a: 0
```
```quiz
q: Which loop gives each name with its number?
a: for name, n in counts.items():
```
```quiz
q: Where does print("winner:", best) go, inside the loop or after it?
a: After it, at the left edge.
```

## mistakes
- Writing `counts[vote] += 1` for a vote not seen yet: Python stops with a KeyError. Use `counts.get(vote, 0) + 1`, which starts from 0.
- Putting `top = 0` inside the loop: it forgets the best on each turn. Make it once, before the loop.
- Printing the winner inside the loop: it prints on every turn. Put that print after the loop.

## next
Next: the terminal, and the first script of the shell, bash.
