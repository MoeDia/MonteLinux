---
id: harmony-stack-map
title: Harmony, one map of the whole stack
part: projects
order: 10
minutes: 15
needs: [rust-small-tool]
---
## idea
Every program you wrote sits on a stack of layers. Read it from the bottom.

```term hardware
the machine itself: the processor, the memory, the disk, the screen
```

```term kernel
the core of the system: it runs programs and keeps the files; programs ask it for things
```

```term libc
the C library nearly every program calls to ask the kernel for something; on this PC it is glibc
```

```term stack
the software stack: the layers on top of each other, from hardware up to your data
```

Above libc come the programs: Sway, Neovim, bash, wc. Then the languages, ways to write one more program. C and Rust become programs of their own; Python, Lua and Bash text is run by a program. Data sits on top: files and tables that programs hand to one another.

Each layer has its folder. `/dev` shows the hardware, `/boot` holds the kernel, `/usr/lib` holds libc, `/usr/bin` the programs. `/etc` holds their settings, `/var` what they keep, `/home` your data.

When this PC starts, it climbs the stack. The firmware wakes the hardware and starts GRUB. GRUB loads the kernel and a small set of first files, the initramfs. The kernel finds your disk and starts the first program, runit. runit starts the services, logs you in on the first console, and your login shell starts Sway.

In `echo hello | wc -c`, bash runs `echo` itself and starts one more program, `wc`. A pipe carries the bytes between them, and the pipe belongs to the kernel. Both bash and wc ask for it through libc.

## example
One line of Bash, and four layers at work.

```bash
echo hello | wc -c
```

```output
6
```

Five letters and a newline: 6 bytes.

## exercise
Find the layers on this PC, then keep the map in a file.

Press `Super+Enter`. Type each line and press `Enter`, reading what it prints:

```bash
uname -sr
ls /boot
ldd /usr/bin/wc
head -c 4 /usr/bin/wc | od -c
xbps-query -o /usr/bin/wc
ps -p 1 -o comm=
```

Then type `mkdir -p ~/code/harmony && cd ~/code/harmony` and `nvim stack.txt`. Write the six layers, bottom first, one to a line. Save and quit, then type `paste -sd ' ' stack.txt`.

Last, predict: which of `/usr/bin/nvim`, `/usr/bin/python3` and a file `hello.py` will `ldd` say uses libc? Try each.

```hint
ldd only understands programs in machine code. Ask which program reads hello.py.
```

```answer
uname -sr: Linux and the kernel's version (6.18.something). ls /boot: vmlinuz and initramfs files with that version. ldd: a line with libc.so.6 => /usr/lib/libc.so.6. od -c: 177 E L F, the mark of a program in machine code. xbps-query -o: the package that owns wc, coreutils. ps: runit, the first program.

paste prints: hardware kernel libc programs languages data

nvim and python3 both name libc.so.6. hello.py is text, so ldd says it is not a dynamic executable; python3 runs it, and python3 calls libc.
```

## quiz
```quiz
q: Which layer owns the pipe between echo and wc?
a: The kernel.
```

```quiz
q: Which layer do C, Rust and Python programs all call to reach the kernel?
a: libc
```

```quiz
q: Which program does the kernel start first on this PC?
a: runit
```

## mistakes
- Thinking a pipe is something bash does: bash only asks; the kernel makes and keeps it.
- Counting libc as part of your program: it is shared by nearly every program. `ldd` shows where it lies.
- Thinking `hello.py` is a program of its own: `python3` is the program, `hello.py` is its text.

## next
Next, one small program in five languages, and the one system call they all end in.
