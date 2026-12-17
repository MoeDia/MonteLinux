---
id: tests-first
title: A test before the code
part: programming
order: 480
minutes: 15
needs: [git-remote]
---
## idea
An assert line is a claim about your code. When the claim is true, Python goes on. When it is false, Python stops.

```term assert
assert CONDITION does nothing when it is true; when false, it stops the program with AssertionError
```

Claims like these, kept in a file, make a test file.

```term test file
a program that runs your code on answers you know, and stops loudly when one comes out wrong
```

Write the test before the function.

```term test first
writing the test before the code, so you watch it fail before you make it pass
```

Run it then, and it fails: the function does not exist yet. That failure is proof. A test that can never fail checks nothing. Then write the code and run the test again: ok.

The test lives in test.py, the function in total.py, side by side in one folder. The first line of test.py joins them.

```term import
from MOD import NAME loads MOD.py from the running file's folder, or a package, and gives you NAME
```

So `from total import total` takes the function total out of total.py. Without total.py, Python stops at that line: `ModuleNotFoundError: No module named 'total'`.

The test stays after that. Change total next month, run test.py, and you know at once if you broke it.

One warning: `python3 -O` skips every assert. So asserts check your own code, in tests; they never guard what a user types.

## example
The minutes you read this week, added up, and two lines that say what the sum must be.

```python
def total(numbers):
    result = 0
    for n in numbers:
        result = result + n
    return result


assert total([25, 40, 15]) == 80
assert total([]) == 0
print("ok")
```
```output
ok
```

## exercise
Write test.py first, watch it fail, then write total.py and watch the test pass.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/test && cd ~/code/test` and press Enter. Type `nvim test.py`, press i, and type:

```python
from total import total

assert total([1, 2, 3]) == 6
assert total([]) == 0
print("ok")
```

Press Esc, type `:wq` and press Enter. Run `python3 test.py`. Read the last line of what it prints.

Now `nvim total.py`, press i, and type the first five lines of the example. Neovim indents after a colon, so type no spaces of your own; before `return`, press Backspace until the cursor sits under the f of for. Save with Esc and `:wq`. Run `python3 test.py` again.

Last, think: a friend writes `def total(numbers): return len(numbers) * 2`. Does your test.py still print ok? Write one more assert that catches it.

```hint
Work out len([1, 2, 3]) * 2 and len([]) * 2 by hand.
```

```answer
The first run ends with ModuleNotFoundError: No module named 'total'. Good: the test fails before the code exists.

total.py:
def total(numbers):
    result = 0
    for n in numbers:
        result = result + n
    return result

The second run prints ok.

The friend's total gives 6 for [1, 2, 3] and 0 for [], so your test passes a wrong function. assert total([10]) == 10 catches it: the friend's version gives 2.
```

## quiz
```quiz
q: What does Python raise when an assert's condition is false?
a: AssertionError
```
```quiz
q: Which line takes the function total out of total.py?
a: from total import total
```
```quiz
q: What should a new test do before you write the code?
a: Fail.
```

## mistakes
- Writing the code first and the test after: you never see the test fail, so you never know it can. Run the test once before the code exists.
- Writing `total([]) == 0` without assert: Python works it out and throws the answer away. Start the line with assert.
- Checking what a user typed with assert: `python3 -O` removes the check. Use an if and an error message for that.

## next
Next: pytest, a tool that finds every test and runs it for you.
