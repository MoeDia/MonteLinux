---
id: deployment-basics
title: A program that runs from anywhere
part: programming
order: 180
minutes: 18
needs: [tests-pytest, paths-in-code]
---
## idea
Up to now you started Python yourself: `python3 hello.py`, in the folder of the file.

```term deploy
to put a program where it runs for real: another folder, another computer, a timer at night.
```

Out there nobody types `python3` in front of it. The file must say itself how it runs. Three things make that work.

First, the shebang: the first line, which names the program that runs the file. For Python it reads `#!/usr/bin/env python3`. `env` looks `python3` up in PATH and starts it.

```term PATH
the list of folders the shell searches, in order, for a command typed by its name.
```

Second, the execute permission, which lets a file run as a program. `chmod +x` sets it. Without it, `./hello.py` stops with Permission denied.

Third, nothing may depend on the folder you stand in. A relative path starts in the working folder, and a timer starts your program in another one. Build paths from `Path.home()` instead.

On this PC, `~/.local/bin` is in PATH, so a runnable file there works by its name alone. For a project with packages, `uv tool install` does the same job properly: it gives the program its own private Python packages and puts a link to its command in that folder. `uv tool dir --bin` prints which folder that is.

## example
Open a terminal with `Super+Return`. Make a folder and a two-line Python file in it:

```bash
mkdir -p ~/code/deploy && cd ~/code/deploy
printf '#!/usr/bin/env python3\nprint("hello from anywhere")\n' > hello.py
```

Run it by its own name. The first try fails, and the `echo` after `||` runs. `chmod +x` fixes it:

```bash
./hello.py || echo "no permission yet"
chmod +x hello.py
./hello.py
```

```output
bash: ./hello.py: Permission denied
no permission yet
hello from anywhere
```

Now from the top folder, and then by name alone, after a copy into `~/.local/bin`:

```bash
cd / && ~/code/deploy/hello.py
cp ~/code/deploy/hello.py ~/.local/bin/hello
hello
```

```output
hello from anywhere
hello from anywhere
```

## exercise
First, guess which file starts when a shebang says `/usr/bin/env python3`. Check with `command -v python3`, and look at the folders with `echo $PATH`.

Then make a real command with `uv`. In `~/code/deploy`, run `uv init --package greet` and look at what it made with `eza --tree greet`. Go into `greet`, run it with `uv run greet`, then install it with `uv tool install .` (the dot is this folder). Go to your home with `cd ~` and type `greet`. Where did the command land? Remove it again with `uv tool uninstall greet`, and remove the plain copy with `rm ~/.local/bin/hello`. If a `uv` command answers differently, `uv init --help` and `uv tool --help` show the current options.

Last, find the gap. A script `notes.py` prints `Path("notes.txt").read_text()`, and `notes.txt` sits next to it in `~/code/deploy`. There, `./notes.py` works. A timer starts it in your home folder: `FileNotFoundError`. Why? Write the path that works from anywhere.

```hint
env does what the shell does when you type a name. For the gap, ask in which folder a relative path starts.
```

```answer
command -v python3 prints /usr/bin/python3: the first python3 in PATH.

uv init --package greet makes a project with pyproject.toml, README.md and src/greet/__init__.py. Its pyproject.toml has a [project.scripts] line, greet = "greet:main", which names the command and the function it runs.

uv run greet prints: Hello from greet!

After uv tool install . the command greet works from any folder. uv tool dir --bin prints the folder it landed in, ~/.local/bin.

The gap: notes.txt is looked for in the working folder, your home, where it is not. This names it from anywhere:

Path.home() / "code" / "deploy" / "notes.txt"
```

## quiz
```quiz
q: Which command gives `hello.py` its execute permission?
a: `chmod +x hello.py`
```

```quiz
q: Which first line makes a Python file start as `./hello.py`?
a: `#!/usr/bin/env python3`
```

```quiz
q: What does bash say for a file that has no execute permission?
a: Permission denied.
```

```quiz
q: Which command installs a uv project as a command you can type from anywhere?
a: `uv tool install .`, run in the project's folder.
```

## mistakes
- Forgetting `chmod +x`. bash answers Permission denied.
- Putting anything before `#!`, even an empty line. Those two characters must come first, or the shebang is ignored.
- Opening a file by a relative path. The program finds it only in the folder you tried it in; build the path from `Path.home()`.
- Installing packages for a command with `pip` into the system Python. Use `uv tool install`, which keeps each command's packages apart.

## next
Next, security basics: where a secret belongs, and where it never goes.
