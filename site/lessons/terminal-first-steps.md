---
id: terminal-first-steps
title: The terminal opens
part: system
order: 180
minutes: 12
needs: [six-keys]
---

## idea
`Super+Return` opens a terminal. On this PC the terminal is foot: a plain black window, nearly opaque, with green text where the shell is ready for you.

```term terminal
a window where you type orders for the computer, one line at a time
```

```term shell
the program inside the terminal that reads each line you type and runs it; here it is bash
```

```term command
one line for the shell: a program's name first, then the words it is given
```

```term prompt
the text the shell prints when it waits for your next command
```

The prompt here is short. First comes the name of the folder you are in, in green; your home folder shows as `~`. Inside a git project, the branch name follows in grey. Last comes `❯`. It is white when all went well and turns red when the command before it failed. You type after the `❯` and press `Enter` to send the line.

Three commands find your way. `pwd` prints the folder you are in. `ls` lists what it holds, folders first. `cd` and a folder's name moves into it; `cd` alone takes you home. Big and small letters differ: `LS` is not `ls`.

A few keys belong to foot itself. `Ctrl+Shift+C` copies the text you marked with the mouse, and `Ctrl+Shift+V` pastes. `Shift+PageUp` and `Shift+PageDown` scroll back through what has gone past. `Ctrl+=` and `Ctrl+-` make the text bigger or smaller, and `Ctrl+0` resets it. `Ctrl+Shift+N` opens a second terminal. `Ctrl+C` does not copy here: it stops the program that is running.

## example
Open a terminal and look around.

```keys
Super+Return      a terminal opens; the prompt reads ~ ❯
pwd  Enter        /home/ and your name: the folder you are in
ls  Enter         your folders: Desktop, Documents, Downloads, Music, Pictures and more
cd Pictures  Enter   the prompt now reads Pictures ❯
cd  Enter         the prompt reads ~ ❯ again
```
```output
~ ❯ pwd
/home/you
~ ❯ cd Pictures
Pictures ❯ cd
~ ❯
```

## exercise
Open a terminal. Go into `Downloads`, print where you are, then come home. Next type `sleep 30` and press `Enter`: the prompt goes away while `sleep` waits. Stop it before the 30 seconds are up. Then type `nothinghere` and press `Enter`, and watch the colour of the `❯` that follows. Last, make the text one step bigger, then reset it.

```hint
The key that stops a running program is the one that copies in other places, but here it does not copy.
```

```answer
Super+Return, then:
  cd Downloads     the prompt reads Downloads ❯
  pwd              prints /home/you/Downloads
  cd               the prompt reads ~ ❯
  sleep 30         no prompt; press Ctrl+C and it comes back
  nothinghere      bash: nothinghere: command not found, and the next ❯ is red
Ctrl+=  makes the text bigger; Ctrl+0 resets it.
```

## quiz
```quiz
q: Which key opens a terminal?
a: Super+Return
```
```quiz
q: The ❯ in the prompt is red. What does that tell you?
a: The command before it failed.
```
```quiz
q: How do you paste into foot?
a: Ctrl+Shift+V
```
```quiz
q: What does cd with nothing after it do?
a: It takes you back to your home folder.
```

## mistakes
- Pressing `Ctrl+C` to copy: it stops the running program instead. Mark the text and press `Ctrl+Shift+C`.
- Typing the `❯` or a `$` you saw in an example: the shell reads it as part of the command. Type only what follows it.
- Typing `Cd` or `LS`: big and small letters differ, and bash says `command not found`. Type them in small letters.

## next
Next you learn how a path names any place on this PC, from the very top down to your own files.
