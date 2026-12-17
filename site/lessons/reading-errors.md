---
id: reading-errors
title: Read the error, not the panic
part: system
order: 220
minutes: 12
needs: [copy-move-remove]
---

## idea
When a command fails, two things tell you. The `❯` in the next prompt turns red. And the command usually prints one line that says what went wrong. That line is a short sentence with three parts: who spoke, what it could not use, and why.

```text
mv: cannot stat 'japn': No such file or directory
```

`mv` spoke. `japn` is the name it could not find. `No such file or directory` is the reason. Fix the name, not the reason: here the folder is `japan`, misspelt.

```term exit code
a number every command leaves behind when it ends: 0 means it went well, anything else means it failed
```

The shell keeps the last exit code in `$?`. `echo $?` prints it, and the red `❯` is drawn from it. A few codes come back often: `1` is a plain failure, `2` usually means the command was called the wrong way, and `127` means bash found no program by that name.

`command not found` has two causes. Either you misspelt the name, or the program is not installed. To find out which package holds it, search Void's package list:

```bash
xbps-query -Rs <name>
```

Read the first error, not the last. One mistake often causes more lines below it, and those only repeat the first.

Errors travel on their own channel, called stderr, so they still reach your screen when a command's normal output goes into a file.

## example
Two failures, and the code each leaves.

```bash
mv japn japan-old
echo $?
fastfetchh
echo $?
```
```output
mv: cannot stat 'japn': No such file or directory
1
bash: fastfetchh: command not found
127
```

## exercise
Type `cat nothing.txt` in your home and read the error. Who spoke? It is not called `cat`. Then find out whether a program named `cowsay` is installed, and if not, whether Void has a package for it. Do not install it.

```hint
Remember the aliases from the last lesson: cat on this PC is another program. To check if a command exists, just run it and read what bash says.
```

```answer
cat nothing.txt     [bat error]: 'nothing.txt': No such file or directory (os error 2)
                    bat spoke, because cat is an alias for bat here.
cowsay              bash: cowsay: command not found  (and echo $? prints 127)
xbps-query -Rs cowsay
                    a line such as  [-] cowsay-3.04_1  Configurable talking cow
                    [-] means Void has it and it is not installed; [*] would mean installed.
```

## quiz
```quiz
q: In "mv: cannot stat 'japn': No such file or directory", which word do you fix?
a: japn, the name it could not find.
```
```quiz
q: Which exit code means a command went well?
a: 0
```
```quiz
q: bash says "command not found" for a real program. How do you find the package that holds it?
a: xbps-query -Rs and its name
```

## mistakes
- Reading only the last line of a long error: the first one is usually the cause. Scroll up with `Shift+PageUp`.
- Changing the command's options when the error names a file: the name is what to fix.
- Running a command again and again hoping it works: read the message once, slowly, and change one thing.

## next
Next you learn where every command explains itself: its help, its manual and short examples.
