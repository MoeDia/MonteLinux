---
id: tests-pytest
title: pytest runs your tests for you
part: programming
order: 280
minutes: 15
needs: [tests-first]
---
## idea
A test file of plain asserts stops at its first false one. The rest never run.

```term pytest
a Python tool that finds the test functions in a folder, runs each one, and reports every result
```

pytest reads the files whose names start with `test_`, like test_total.py, or end in `_test.py`. In them it calls every function whose name starts with test.

```term test function
a function whose name starts with test; pytest calls it, and it passes unless something raises
```

Inside, you write plain asserts. When one is false, pytest shows both sides, such as `assert 0 == 1`: what the code gave and what you wanted. Then it goes on with the next test.

The report: a dot for each pass, an F for each fail. A FAILED line names each failed test. The last line counts them.

pytest is not part of Python, and on this PC Python packages come through uv. `uvx pytest -q` runs it; `-q` keeps the report short.

```term uvx
runs a Python tool without installing it: the first run downloads it, later runs reuse that copy
```

The first run needs the internet once. `uvx pytest --collect-only -q` lists the tests pytest found, without running them.

## example
Two tests for total, in a file named test_total.py; the second is wrong on purpose. pytest runs both. The `sed` only cuts the time off the last line.

Save this as total.py in `~/code/test`:

```python
def total(numbers):
    result = 0
    for n in numbers:
        result = result + n
    return result
```

Save this as test_total.py next to it:

```python
from total import total


def test_adds():
    assert total([25, 40, 15]) == 80


def test_empty():
    assert total([]) == 1
```
```bash
cd ~/code/test
uvx pytest -q --tb=no | tail -n 2 | sed 's/ in .*//'
```
```output
FAILED test_total.py::test_empty - assert 0 == 1
1 failed, 1 passed
```

## exercise
Fix test_total.py so both tests pass, break one on purpose, then fix it again.

Press Super+Enter: a terminal opens. Type `cd ~/code/test` and press Enter. Open `nvim test_total.py`. Make the first test check `total([1, 2, 3]) == 6` and the second `total([]) == 0`. Save with `:wq`. Run `uvx pytest -q`.

Now break it: open the file, press G, then $: the cursor is on the last 0. Type r1: it becomes 1. Save, run `uvx pytest -q`, and read the report. Then change it back with r0 and run once more.

Predict too: test.py from the last lesson sits in the same folder. Does pytest run it?

```hint
Read pytest's naming rule again, letter by letter, for test.py.
```

```answer
test_total.py:
from total import total


def test_adds():
    assert total([1, 2, 3]) == 6


def test_empty():
    assert total([]) == 0

uvx pytest -q shows two dots and 2 passed.

With 1 instead of 0: .F, then assert 0 == 1 under test_empty, then 1 failed, 1 passed. After r0: 2 passed again.

test.py is not run: its name has no underscore after test, so pytest skips it.
```

## quiz
```quiz
q: Which start of a file's name makes pytest read it, as in test_total.py?
a: test_
```
```quiz
q: Which letter does pytest print for a test that failed?
a: F
```
```quiz
q: A function is called week_adds. Does pytest run it?
a: No. Its name does not start with test, so pytest never calls it.
```

## mistakes
- Naming the file tests.py or check.py: pytest skips it and says no tests ran. Name it test_something.py.
- Running pytest in another folder: it finds that folder's tests, not yours. `cd` into the project first.
- A comparison without assert in a test function: the test passes whatever the code returns. Start the line with assert.

## next
Next: a program that runs by its own name, from any folder.
