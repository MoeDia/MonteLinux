---
id: harmony-which-language
title: Harmony, which language for which job
part: projects
order: 70
minutes: 15
needs: [harmony-services]
---
## idea
Nobody picks a language for its looks. You pick it for the job.

```term glue
a small script that starts other programs and passes data between them
```

```term hot path
the code that runs so often, or must be so fast, that its speed is what you feel
```

Look at this PC, one job at a time:

- **Sway and foot are C.** They draw every frame and answer every key: a hot path, so they must be fast.
- **Neovim is C, and its settings are Lua.** Lua is small and made to be embedded.
- **Bash is the glue.** A script that runs programs in order and passes their text on is Bash's job.
- **Python is for tools that hold data,** and for anything that outgrows a short script.
- **Rust is for tools that must be fast and safe.** ripgrep, fd, eza, bat and delta are Rust.
- **SQL is for data that many programs share.** PostgreSQL keeps it.
- **HTML, CSS and JavaScript are for pages:** they are what a browser reads.

A rule: start with the simplest language that does the job. Move to a stronger one only when you can say why: too slow, too fragile, too big to hold in your head.

Three questions choose. Does it run once, or all day? Does it hold data of its own? Must it be fast? If the whole job is "run these programs in this order", it is glue.

When you run a file, the kernel reads its first bytes to know what it is. `177 E L F` means machine code, run as it is. `#!` means a script: start the program named on that line, and give it this file.

## example
Your own PC shows which commands are machine code and which are scripts.

```bash
for p in wc ldd; do printf '%s ' $p; head -c 2 /usr/bin/$p | od -An -c; done
```

```output
wc  177   E
ldd    #   !
```

`wc` starts with the mark of machine code; `ldd` with `#!`, the mark of a script.

## exercise
Choose a language for a real job of yours, and write down why.

First type `head -n 1 /usr/bin/ldd`: which program reads that script?

Then think of a job you have, such as giving 200 photos better names. In `~/code/harmony`, type `nvim choice.txt` and write four lines, each finished in your own words:

```text
job:
language:
reason:
switch if:
```

The last line names the sign that would make you take another language. Save and quit.

```hint
Ask the three questions: once or all day, data or none, fast or not.
```

```answer
head prints a #! line naming bash: ldd is a Bash script.

One good choice.txt:
job: give 200 photos better names
language: Python
reason: loops, names and dates are easy to write and read
switch if: it takes minutes instead of seconds

Yours can differ. What matters is that the reason names the job, and the last line names a sign you could see.
```

## quiz
```quiz
q: Which language is the glue on a Linux desktop?
a: Bash.
```

```quiz
q: Why are Sway and foot written in C?
a: They draw every frame and answer every key, so they must be fast.
```

```quiz
q: A Bash script starts to hold data of its own. Where do you move it?
a: To Python.
```

## mistakes
- Choosing a language because it is new or loved, not because of the job: the tool fits you, not the problem. Ask the three questions first.
- Writing a long program in Bash: once it holds data, it breaks in quiet ways. Move it to Python.
- Rewriting something that works in a faster language before measuring that it is slow: the work buys nothing. Time it first.

## next
This ends the harmony series; the daily review keeps what you learnt, and every project from here can use any layer of the map.
