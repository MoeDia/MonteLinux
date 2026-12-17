---
id: harmony-same-program
title: Harmony, one program in five languages
part: projects
order: 20
minutes: 20
needs: [harmony-stack-map]
---
## idea
A program cannot touch the screen or a file by itself. It asks the kernel, and such a request is a system call.

```term syscall
a system call: a request a program makes to the kernel, such as write or openat
```

```term strace
a tool that prints every system call another program makes
```

```term descriptor
a file descriptor: the small number the kernel gives an open file; 0 is input, 1 output, 2 errors
```

strace shows each call as its name, the arguments in brackets, and the kernel's answer after the equals sign. `write(1, "hi\n", 3) = 3` says: write to file descriptor 1, the standard output, these 3 bytes (h, i and a newline). The kernel answers 3: all three written.

The same one line, hi, in five languages:

- C: `puts("hi")` in `hi.c`, built with gcc.
- Rust: `println!("hi")` in `hi.rs`, built with rustc.
- Python: `print("hi")` in `hi.py`, run by python3.
- Lua: `print("hi")` in `hi.lua`, run by lua5.4.
- Bash: `echo hi` in `hi.sh`, run by bash.

Five spellings. Run strace on each, and the same line shows in every one: `write(1, "hi\n", 3)`. The languages differ in the work around it. C and Rust are compiled, so the work is in your own program, and they make few calls. Python, Lua and Bash text is run by a program, which loads its own libraries and reads your file first, so they make many more.

strace is not installed on this PC. `sudo xbps-install -S strace` adds it for this lesson, and `sudo xbps-remove strace` takes it away again.

## example
A C program prints hi, and strace shows it asking the kernel to write.

```bash
cd ~/code/harmony
printf '#include <stdio.h>\nint main(void){puts("hi");return 0;}\n' > hi.c
gcc -o hi_c hi.c
strace -e trace=write ./hi_c > /dev/null
```

```output
write(1, "hi\n", 3)                     = 3
+++ exited with 0 +++
```

The program's own hi went to `/dev/null`, where bytes vanish. strace writes to the error stream, so its lines still reach the screen.

## exercise
Make the other four programs and trace each one. Then count all their calls.

In `~/code/harmony`, type each line and press `Enter`:

```bash
printf 'fn main(){println!("hi");}\n' > hi.rs
printf 'print("hi")\n' > hi.py
printf 'print("hi")\n' > hi.lua
printf 'echo hi\n' > hi.sh
rustc -o hi_rs hi.rs
```

Predict which part of strace's lines will be the same. Then run `strace -e trace=write ./hi_rs > /dev/null`, and the same with `python3 hi.py`, `lua5.4 hi.lua` and `bash hi.sh` in place of `./hi_rs`.

Last, `strace -c ./hi_c > /dev/null` prints a table whose last row is the total number of calls. Predict which of the five makes the most, then count them all.

```hint
gcc and rustc say nothing when all is well. "No such file" means a build line was skipped.
```

```answer
All five show the same line, letter for letter: write(1, "hi\n", 3) = 3.
In the counts, C makes the fewest calls and Python the most, many times as many as C. python3 loads its own libraries and reads hi.py before it prints. The exact numbers depend on the versions on this PC.
```

## quiz
```quiz
q: What does write(1, "hi\n", 3) = 3 mean?
a: Write 3 bytes to the standard output; the kernel wrote all 3.
```

```quiz
q: Which of the five languages end in the same write call?
a: All of them.
```

```quiz
q: Why does Python make far more calls than C before it prints?
a: python3 loads its libraries and reads the script first.
```

## mistakes
- Thinking the language decides what the kernel sees: the kernel sees system calls, whoever made them.
- Reading strace's lines as the program's output: strace prints on the error stream, the program on the output stream. Send the program's output to `/dev/null` to tell them apart.
- Forgetting `-f` for a script that starts other programs: strace then shows only the script's own calls. Add `-f` to follow the children.

## next
Next, data between programs: the bytes under text, UTF-8 and JSON.
