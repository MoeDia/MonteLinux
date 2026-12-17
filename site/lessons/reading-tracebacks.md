---
id: reading-tracebacks
title: An error is read from its last line
part: programming
order: 250
minutes: 12
needs: [function-arguments]
---
## idea
When Python stops on an error, it prints a report of where it was.

```term traceback
what Python prints when it stops on an error: the lines it was running, then the error itself
```

Read it from the bottom. The last line names the kind of error, then says what went wrong. A NameError is a name Python does not know, and Python often guesses the name you meant. A NameError almost always means a typo, or a name used before its line has run.

Above it, Python copies the line it was running. The `^` marks sit under the exact word. Under a call, `~` marks underline the rest of it.

Above that, a `File` line gives the file and the line number. That is where to go and fix it.

When a function was called, the traceback has one `File` line for each call. The top one is where the run started. The bottom one is where it stopped.

Error lines go to a separate stream from normal output. A pipe only carries normal output, so to send errors through a pipe you add `2>&1`.

```term 2>&1
sends a command's error lines where its normal lines go, here into the pipe
```

## example
Save this as `broken.py`, with its typo:

```python
total = 5
print(totl)
```

Run it and keep only the last three lines Python prints:

```bash
python3 broken.py 2>&1 | tail -n 3
```
```output
    print(totl)
          ^^^^
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim deep.py`, press Enter, then `i`, and type these lines (Neovim may write a note beside line 2; ignore it):

```python
def label(book):
    print(book, "on page", pages)


label("Kokoro")
```

Press Esc, type `:wq` and press Enter. Run `python3 deep.py`. From the traceback alone: how many `File` lines are there, which line number does each give, and which line holds the bug?

```hint
Read the last line first, then the File line just above it: that is the line to open.
```
```answer
There are two File lines. The top one says line 5, in <module>: where the run started, at label("Kokoro"). The bottom one says line 2, in label: where it stopped. The last line reads NameError: name 'pages' is not defined, and the ^ marks sit under pages.

The bug is on line 2: pages was never given a value.
```

## quiz
```quiz
q: Which line of a traceback do you read first, the first or the last?
a: The last.
```
```quiz
q: Which kind of error does Python name for a typo in a variable's name?
a: NameError
```
```quiz
q: What do you add before | so that a pipe also gets the error lines?
a: 2>&1
```
```quiz
q: shelf = ["Ulysses", "Kokoro"], then print(shelf(0)). Which error?
a: TypeError: 'list' object is not callable. Round brackets call; square brackets pick: shelf[0].
```

## mistakes
- Reading from the top: the first line only says a traceback follows. Start at the last line.
- Looking at the wrong line: the bug is on the line the bottom `File` line names. Go to that number.
- Running with a pipe and no `2>&1`: the error skips the pipe and `tail` sees nothing. Add `2>&1` before the `|`.

## next
Next: `return`, so a function can answer with a value instead of printing it.
