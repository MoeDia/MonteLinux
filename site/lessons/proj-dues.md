---
id: proj-dues
title: Project: a tool that guards its key
part: programming
order: 350
minutes: 25
needs: [security-basics-2]
---
## idea
Nothing new today. You build one small tool from what you know. It adds up what members of a club paid. It is tested first and starts by its own name. It refuses to work without a key, and the key is never written in the code.

Build it in four pieces and run something after each one.

- The test: write test_total.py first, and watch it fail.
- The function: total.py, until pytest says 1 passed.
- The tool: dues.py with a shebang, and permissions only you hold.
- The key: it comes from the environment, and a missing key stops the tool.

```term shebang
the first line of a script, such as #!/usr/bin/env python3: it names the program that runs the file
```

Four small habits make a tool you can trust. The test came first, so you saw it fail, then pass: it can tell right from wrong. The shebang and the execute bit let the system start the file as `./dues.py`. The permission 700 keeps everyone else out of it. The key lives in the environment, so the code can be shared while the secret stays with you. No single habit is hard; the work is doing all four every time.

## example
A sum checked by an assert, and a key read from outside. No key is set here.

```python
import os

parts = [25, 40, 15]
key = os.environ.get("DUES_KEY")
assert sum(parts) == 80
print("key set" if key else "no key")
```
```output
no key
```

## exercise
Build the dues tool in its four pieces, in `~/code/dues`.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/dues && cd ~/code/dues` and press Enter.

Piece 1: in nvim, write test_total.py with `from total import total` and one test function, `test_adds`, that asserts `total([25, 40, 15]) == 80`. Run `uvx pytest -q`. First predict: pass or fail?

Piece 2: write total.py with a function total(parts) that returns `sum(parts)`. Run `uvx pytest -q` again.

Piece 3: write dues.py. Its first line is `#!/usr/bin/env python3`. It imports os, sys and total, reads DUES_KEY, stops with `sys.exit("no key")` when it is missing, and otherwise prints `paid` and the total of the numbers given on the command line. Then `chmod 700 dues.py` and `stat -c %a dues.py`.

Piece 4: run `DUES_KEY=abc ./dues.py 25 40 15`, then `./dues.py 25`.

```hint
The numbers on the command line are in sys.argv[1:], as text. int() turns each one into a number.
```

```answer
Piece 1: pytest fails with an error while collecting: No module named 'total'. The function does not exist yet.

test_total.py:
from total import total


def test_adds():
    assert total([25, 40, 15]) == 80

Piece 2, total.py:
def total(parts):
    return sum(parts)

uvx pytest -q now says 1 passed.

Piece 3, dues.py:
#!/usr/bin/env python3
import os
import sys

from total import total

key = os.environ.get("DUES_KEY")
if key is None:
    sys.exit("no key")
print("paid", total([int(a) for a in sys.argv[1:]]))

stat -c %a dues.py prints 700.

Piece 4: DUES_KEY=abc ./dues.py 25 40 15 prints paid 80. ./dues.py 25 prints no key and stops.

If a friend wrote a real key into dues.py and pushed it: first make a new key, because the old one counts as stolen; then change the code to read the new one from the environment.
```

## quiz
```quiz
q: Which line makes dues.py start without typing python3?
a: The shebang: #!/usr/bin/env python3
```
```quiz
q: What does permission 700 let others do with dues.py?
a: Nothing.
```
```quiz
q: Where does the key live?
a: In the environment, never in the code.
```

## mistakes
- Writing total.py before the test: you never see the test fail, so you cannot tell it works. Run the test once before the code exists.
- Typing a real key in front of a command: bash keeps it in its history. Use a throw-away value while learning, and a 600 file for real keys.
- Putting a line, even an empty one, before the shebang: the system no longer finds the program to run it. The shebang is always line 1.

## next
Next: reading documentation, and finding the answer in it yourself.
