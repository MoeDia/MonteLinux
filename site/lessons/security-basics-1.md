---
id: security-basics-1
title: Secrets stay out of the code
part: programming
order: 510
minutes: 15
needs: [deployment-basics]
---
## idea
```term secret
a key, a token or a password: whoever has it can act as you
```

Code gets copied, committed, pushed and shared. A secret written into the code travels everywhere the code goes. Once it is pushed, treat it as stolen: a new commit that deletes it does not delete it from the history. Make a new key and retire the old one.

So the code holds only a name, and the value comes from outside.

```term environment variable
a name and a value that a program receives from whoever starts it; env lists them
```

`NAME=value` in front of a command gives that one command the variable; bash itself does not keep it. In Python, `os.environ.get("NAME")` reads it, and gives None when it is missing.

Every running program carries its own list of environment variables. When bash starts a program, it hands over a copy of its list. A program can change its copy, never its parent's.

Never print a secret either. Output ends up in logs, screenshots and bug reports. Print what proves it arrived, such as its length.

One more place a secret can leak: the line you type. Bash writes every command line to its history file, and on this PC it does so as soon as the line has run. A line that starts with a space is left out, because `HISTCONTROL` includes `ignoreboth`.

## example
A program that asks the environment for its key and prints only the length. Run once with the key in front of the command, once without: `env -u NAME` runs the command with NAME removed.

Save this as key.py in `~/code/security`:

```python
import os

key = os.environ.get("APP_KEY")
if key is None:
    print("no key")
else:
    print("key of", len(key), "characters")
```
```bash
mkdir -p ~/code/security && cd ~/code/security
APP_KEY=abc123 python3 key.py
env -u APP_KEY python3 key.py
```
```output
key of 6 characters
no key
```

## exercise
Write key.py yourself, run it without and with a made-up key, then find where the key leaked anyway.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/security && cd ~/code/security` and press Enter. Type `nvim key.py`, press i, and type the example's program. Neovim indents after each colon; before `else:` press Backspace until the cursor is under the i of if. Save with Esc and `:wq`.

Run `python3 key.py`. Then run `APP_KEY=abc123 python3 key.py`. The value never appeared in the output.

Now find the leak. Type `echo $HISTFILE` and press Enter: bash names its history file. Type `grep APP_KEY $HISTFILE` and press Enter. Then type the run line once more, with a space in front of it, and grep again. Use only made-up values like abc123 while you practise.

```hint
The program printed no secret. Ask what bash keeps of every line you type.
```

```answer
python3 key.py prints: no key
APP_KEY=abc123 python3 key.py prints: key of 6 characters

echo $HISTFILE names the history file, usually ~/.bash_history. grep finds your line there, abc123 included: the typed line leaked the key, not the program.

The line typed with a space in front does not show up in the grep: ignoreboth keeps it out of the history.

The next lesson moves the key into a file only you can read, so no typed line holds it.
```

## quiz
```quiz
q: What does os.environ.get("NAME") give when NAME is not set?
a: None
```
```quiz
q: Which Python function gives the number of characters in key, safe to print?
a: len
```
```quiz
q: A key was pushed and then deleted in the next commit. Is it still secret?
a: No. It is in the history: make a new key and retire the old one.
```

## mistakes
- A key written in the code "for now": it goes with the next commit and the next push. Read it from the environment from the first line.
- `print(key)` while debugging: the secret lands on the screen and in every log. Print `len(key)` instead.
- A real key typed in front of a command: it lands in `~/.bash_history`. Keep keys in a file, as the next lesson shows.

## next
Next: a file only you can read, for the keys you keep.
