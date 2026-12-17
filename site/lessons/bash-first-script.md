---
id: bash-first-script
title: The terminal's orders in a file
part: programming
order: 240
minutes: 13
needs: [terminal-first-steps]
---
## idea
Every line you type at the prompt can live in a file instead. The shell then reads the file and runs its lines, top to bottom.

```term script
a text file of shell commands, run from the top line down.
```

```term shebang
the first line, `#!/usr/bin/env bash`: it names the program that runs the file.
```

`echo` prints the words after it. A line that starts with `#` is a comment: bash skips it, so it is a note for people.

A new file may be read, but not run. `chmod +x` gives it the mark that lets it run.

```term execute permission
the mark that lets a file run as a program; `chmod +x` sets it.
```

Then run it as `./morning.sh`. The `./` means this folder. A bare name, `morning.sh`, is looked for only in the folders that hold programs, not where you are.

When you run `./morning.sh`, Linux opens the file and reads its first two characters. `#!` means: run the program named on this line, and give it the file. So `/usr/bin/env` finds bash, and bash reads the file line by line. Much of a Linux desktop is made of small scripts like this one.

## example
Open a terminal with `Super+Return`. Make a practice folder and go into it:

```bash
mkdir -p ~/code/bash && cd ~/code/bash
nvim morning.sh
```

Press `i` and type these lines, then press Esc, type `:wq` and press Enter:

```bash
#!/usr/bin/env bash
# morning.sh: two orders, one file
echo "Good morning"
echo "Today the terminal works for me"
```

Give it the mark and run it:

```bash
chmod +x morning.sh
./morning.sh
```

```output
Good morning
Today the terminal works for me
```

Some programs that came with this PC are scripts too. `ldd` is one. Look at its first line:

```bash
head -n 1 /usr/bin/ldd
```

It starts with `#!` and names bash: the same mark as yours.

## exercise
First, guess: what does `echo ls` print, the word `ls` or your files? Type it and see.

Then, in `~/code/bash`, write `hello.sh` with four lines: the shebang; `echo "Good evening"`; `echo "In this folder:"`; and `ls`. Make it runnable and run it.

Last, guess before you try. Type `chmod -x hello.sh`, then `./hello.sh`. What does bash say? Now try `bash hello.sh`: does it run? Put the mark back with `chmod +x hello.sh`.

```hint
The first line is exactly `#!/usr/bin/env bash`, with no space or empty line before the `#`.
```

```answer
echo ls prints the word ls: echo never runs it.

hello.sh:

#!/usr/bin/env bash
echo "Good evening"
echo "In this folder:"
ls

chmod +x hello.sh
./hello.sh

It prints Good evening, In this folder:, then the files, among them hello.sh and morning.sh.

Without the mark, ./hello.sh gives "Permission denied". bash hello.sh still runs: bash only reads the file as text, so the file is not run as a program and needs no mark.
```

## quiz
```quiz
q: Which command gives a file its execute permission?
a: `chmod +x`
```

```quiz
q: What does the `./` in `./hello.sh` mean?
a: This folder. Without it, bash looks only in the folders that hold programs.
```

```quiz
q: Which character starts a comment in bash?
a: `#`
```

## mistakes
- Forgetting `chmod +x`. Running the file then says "Permission denied". Give it the mark once; it stays.
- Typing `hello.sh` with no `./`. Bash says "command not found", as this folder is not searched. Type `./hello.sh`.
- A space or an empty line before `#!`. The shebang is then ignored. It must be the very first characters of the file.

## next
Next, variables in bash, and the quotes that keep a value whole.
