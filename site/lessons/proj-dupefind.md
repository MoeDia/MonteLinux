---
id: proj-dupefind
title: The duplicate finder and its benchmark
part: programming
order: 1430
minutes: 25
needs: [proj-snake]
---
## idea
A claim in a README, such as "fast", needs a number with its date, from a command anyone can run.

```term benchmark
a measurement of how long a program takes, made by a command anyone can run again
```

`date +%s%N` prints the time as one long number: nanoseconds since the start of 1970. Read it before and after, and subtract. Divide by 1000000000 for seconds, by 1000000 for milliseconds. `$(( ))` is bash doing whole-number sums, so the rest is dropped.

One run proves little. The first may wait for the disk; the next finds the file in memory. Another program may be busy. So run it three times or more, and keep the middle number.

```term page cache
the part of RAM where the kernel keeps file contents it read or wrote, to have them at once again
```

A good line says four things: the date, the number, the command, and on what it ran. Then next year you, or anyone, can run it again and compare.

Only compare what is alike: the same PC, the same files, the same build. `rustc` alone makes a build for trying; `rustc -O` works longer, and often makes a faster program. Measure the second: it is the one people run.

## example
A command that takes a little over a second, timed in whole seconds:

```bash
start=$(date +%s%N)
sleep 1.2
end=$(date +%s%N)
echo "$(( (end - start) / 1000000000 )) s"
```
```output
1 s
```

## exercise
Press Super+Enter: a terminal opens. Make the project; the `.gitignore` keeps out the program and the big test files:

```bash
mkdir -p ~/code/projects/dupefind && cd ~/code/projects/dupefind
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
printf 'dupefind\n*.bin\n' > .gitignore
git add .gitignore && git commit -m "add .gitignore"
```

The test first. Save this as `test.sh` and commit it as `add tests`:

```bash
head -c 1000000 /dev/zero > a.bin
cp a.bin b.bin
./dupefind
echo x >> b.bin
./dupefind
```

`head -c` takes the first million bytes; `/dev/zero` gives zeros without end. Then save `main.rs`:

```rust
fn same(a: &str, b: &str) -> bool {
    std::fs::read(a).unwrap() == std::fs::read(b).unwrap()
}

fn main() {
    println!("{}", same("a.bin", "b.bin"));
}
```

Run `rustc -O -o dupefind main.rs`, then `bash test.sh`: `true`, then `false`. Commit it as `add code`. Then save `bench.sh`:

```bash
head -c 200000000 /dev/zero > a.bin
cp a.bin b.bin
for run in 1 2 3; do
  start=$(date +%s%N)
  ./dupefind
  end=$(date +%s%N)
  echo "$(( (end - start) / 1000000 )) ms"
done
```

Run `bash bench.sh`. Commit it as `add benchmark`. Write `README.md`: `# dupefind`, a sentence, then your own line of this shape, with today's date and your middle number:

```text
On 2026-11-24: 85 ms, the middle of 3 runs of bash bench.sh, on a Ryzen PC
```

Commit it as `add README`. Then say why "fast" is no claim, and what makes a number one.

```hint
./dupefind: No such file means rustc has not built it yet. The middle of 90, 85, 120 is 90.
```

```answer
bash test.sh prints true, then false.

README.md:
# dupefind

Says if two files hold the same bytes.

On 2026-11-24: 85 ms, the middle of 3 runs of bash bench.sh, on a Ryzen PC

(Your date and number will differ.)

Why: "fast" has no number, so nobody can check it. A number needs its date and the command that made it, so it can be run again; several runs, the middle kept; the same PC, files and build, or two numbers cannot be compared. bench.sh writes its files just before it reads them, so every run finds them in the page cache: its number is for a file in memory, and says nothing of the disk.
```

## quiz
```quiz
q: What does a claim such as "fast" need besides a number and a command?
a: A date.
```
```quiz
q: Of three runs, which number do you keep?
a: The middle one.
```
```quiz
q: Which flag asks rustc for a faster program?
a: -O
```

## mistakes
- A number with no date: nobody knows which program, or which PC, it was. Write the date and the machine with it.
- The best of three runs kept: it was luck. Keep the middle, which is nearer the truth.
- A build without `-O` measured: nobody runs that one. Measure the build people use.

## next
Next: a log that grows, in C, and the tools that find what goes wrong in it.
