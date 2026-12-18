---
id: recursion
title: A function that calls itself
part: programming
order: 300
minutes: 15
needs: [scope]
---
## idea
In the example, `countdown(3)` prints 3, then calls `countdown(2)`. That call prints 2 and calls `countdown(1)`, and so on, until `countdown(0)` prints `go`.

```term recursion
a function that calls itself, on a smaller piece of the problem each time
```
```term base case
the call that answers at once, without calling itself; every recursion needs one
```

Each call has its own local `n`. The call for 3 keeps its 3 while the call for 2 runs. Python keeps each unfinished call waiting until the call below it returns. When `countdown(0)` runs, three calls wait for it; then `go` prints and they finish one by one, upward.

The `if n == 0` line is the base case. Without it the calls never stop, and Python ends them with a RecursionError. By default it allows about a thousand calls waiting at once; `python3 -c 'import sys; print(sys.getrecursionlimit())'` shows the limit.

Before the base case, every call must make the problem smaller: `n - 1` moves toward 0. A call that passes `n` again goes nowhere.

## example
A countdown that asks itself for the rest.

```python
def countdown(n):
    if n == 0:
        print("go")
        return
    print(n)
    countdown(n - 1)

countdown(3)
```
```output
3
2
1
go
```

## exercise
Predict first: what does `countdown(2)` print? Four lines or three?

Then press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim countdown.py`, press Enter, then `i`, and type the example. Press Esc, type `:wq`, press Enter, and run `python3 countdown.py`.

Last, break it on purpose: change `countdown(n - 1)` to `countdown(n)`, save, and run `python3 countdown.py 2>&1 | tail -n 1`. Read the last line, then put `n - 1` back.

```hint
Each call prints its own n before it calls the next one.
```
```answer
countdown(2) prints 2, then 1, then go: three lines.

countdown.py prints 3, 2, 1, go.

With countdown(n), the last line reads RecursionError: maximum recursion depth exceeded. The call passed n again, so n never reached 0 and the base case never ran.
```

## quiz
```quiz
q: What is the call that answers without calling itself?
a: The base case.
```
```quiz
q: countdown(3) is called. How many calls are waiting when countdown(0) runs?
a: 3
```
```quiz
q: What error does Python raise when calls never stop?
a: RecursionError
```

## mistakes
- A recursion with no base case: it runs until Python raises RecursionError. Write the base case first.
- A call that does not make the problem smaller, such as `countdown(n)`: the base case is never reached. Pass a smaller value, such as `n - 1`.
- Expecting the calls to share one `n`: each call has its own. Hand the value down as an argument.

## next
Next: reading a file line by line, into the lists and sets you now know.
