---
id: rust-first-steps
title: Rust, from the first print
part: programming
order: 1320
minutes: 18
needs: [c-first-program]
---
## idea
Rust is compiled, like C. `rustc hello.rs` reads the whole file and writes a program called `hello` next to it. You run that with `./hello`. Two steps, where Python had one. Then rustc is out of the way: `./hello` runs alone.

There is no long flag line this time. rustc checks hard by default, and its messages explain themselves.

`fn` makes a function. Every program starts in `main`, as in C. Its body sits between `{` and `}`, and each step in it ends with `;`.

`println!` prints a line. The `!` says it is a macro, not a plain function.

```term Rust macro
code called with a !, such as println!; rustc expands it before compiling, and checks it
```

Inside the quotes, `{}` is a hole. The next value after the comma fills it. `{name}` names the variable to put there instead.

```term hole
a {} inside println!'s text: rustc puts the next value there, or the one named, as in {name}
```

In C, only `-Werror` stopped a `printf` with a missing value. rustc stops it with no flag: holes and values must match. To print a brace as it is, double it: `{{}}` prints `{}`.

## example
A first C program, now in Rust:

```rust
fn main() {
    let name = "Ada";
    println!("{name}: hello from Rust");
    println!("2 plus 3 is {}", 2 + 3);
}
```

Saved as `first.rs`, built and run with `rustc first.rs && ./first`:

```output
Ada: hello from Rust
2 plus 3 is 5
```

## exercise
Write `hello.rs`, build it and run it.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust` and press Enter. Type `nvim hello.rs`, press `i`, and write a `main` that prints `Hello from Rust`. Under it, print `2 plus 3 is 5`, with `2 + 3` in a hole. Press Esc and type `:wq`. Type `rustc hello.rs && ./hello`. Type `ls`: `hello` sits next to `hello.rs`.

Then predict, and try: change the second line to `println!("2 plus 3 is {}");`, with no value, and run `rustc hello.rs` again. Does rustc build it?

```hint
rustc reads {} as a hole that wants a value. Count the holes and the values.
```

```answer
hello.rs:

fn main() {
    println!("Hello from Rust");
    println!("2 plus 3 is {}", 2 + 3);
}

It prints:
Hello from Rust
2 plus 3 is 5

With the value gone, rustc refuses: error: 1 positional argument in format string, but no arguments were given. Below it, --> hello.rs:3 and a column, and ^^ under the hole. No new program is made; the old hello stays as it was.
```

## quiz
```quiz
q: What does the ! in println! tell you?
a: It is a macro, not a plain function.
```
```quiz
q: println!("{} and {}", 1); Does it build?
a: No: two holes, one value.
```
```quiz
q: You changed hello.rs. What comes before ./hello shows the change?
a: rustc hello.rs again
```

## mistakes
- `println("hi")` without the `!`: rustc cannot find a function named println, and shows where the `!` goes. Add it.
- Running `./hello` after an edit without rustc: the old program runs, as in C. Build again first: `rustc hello.rs && ./hello`.
- A line without its `;` while another follows: rustc points at the gap. Add the semicolon it shows.

## next
Next in Rust: variables, and why a value cannot change unless you say so.
