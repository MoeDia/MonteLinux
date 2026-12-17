---
id: rust-variables
title: Variables and types in Rust
part: programming
order: 1330
minutes: 18
needs: [rust-first-steps]
---
## idea
`let` makes a variable. In Rust it cannot change once made. To let it change, say so: `let mut`.

```term mutable
able to change after it is made; in Rust, only a name made with let mut
```

Every value has a type, fixed for good. rustc mostly works it out alone. A whole number is `i32`, a number with a point is `f64`. Text in quotes is `&str`. You write the type yourself when you want another one, after a colon: `let level: u8 = 7;`.

```term i32
Rust's usual whole number: 4 bytes, from about minus 2.1 billion to 2.1 billion
```
```term f64
a number with a decimal point, in 8 bytes, such as 1.5
```
```term &str
a piece of text that is only looked at, such as "Ada" in quotes; it cannot grow
```
```term u8
a whole number in one byte: 0 to 255, never negative
```

In Python one name can hold 3, then "three". A mix-up such as `"three" + 1` shows only when that line runs. rustc checks the types of every line first, as gcc does, and a mix-up builds no program. It even refuses `2 + 1.5`: an `i32` and an `f64` do not add. Write `2.0 + 1.5`.

```term static typing
every name's type is settled before the program runs, as in C and Rust: the compiler checks each use
```

A type tells rustc how many bytes a value takes and what they mean. Most errors rustc gives have a code, such as E0384; `rustc --explain E0384` explains it, with an example and the fix.

## example
A player with a name, lives that change, and a speed:

```rust
fn main() {
    let name = "Ada";
    let mut lives = 3;
    lives = lives - 1;
    let speed: f64 = 1.5;
    println!("{name} has {lives} lives at speed {speed}");
}
```

Saved as `player.rs` in `~/code/rust`, then `rustc player.rs && ./player`:

```output
Ada has 2 lives at speed 1.5
```

Take the `mut` away and rustc refuses: error[E0384]: cannot assign twice to immutable variable `lives`, with a help line that shows where `mut` goes.

## exercise
Write `vars.rs`.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust`, then `nvim vars.rs`. In `main`, make a mutable `lives` at 3 and a `name` "Ada". Subtract 1 from `lives`. Print `Ada has 2 lives` with two holes. Then make `level` a `u8` of 7 and print `level 7`. Save, then run `rustc vars.rs && ./vars`.

Then predict, and try: change the level to `let level: u8 = 300;` and run `rustc vars.rs` again. Does rustc build it?

```hint
Look at the term box for u8: how far does it reach?
```

```answer
vars.rs:

fn main() {
    let mut lives = 3;
    let name = "Ada";
    lives = lives - 1;
    println!("{} has {} lives", name, lives);
    let level: u8 = 7;
    println!("level {}", level);
}

It prints:
Ada has 2 lives
level 7

With 300, rustc refuses: error: literal out of range for `u8`, and a note that the range of u8 is 0..=255. No new program is made. Put 7 back.
```

## quiz
```quiz
q: let x = 4; x = 5; What makes it build?
a: let mut x = 4;
```
```quiz
q: What type does rustc give to let n = 7;?
a: i32
```
```quiz
q: Can a u8 hold 300?
a: No: a u8 holds 0 to 255.
```

## mistakes
- Changing a name made without `mut`: rustc stops with E0384. Add `mut` where its help line shows.
- Adding an `i32` to an `f64`, such as `2 + 1.5`: rustc refuses. Write both with a point, `2.0 + 1.5`.
- A `u8` that goes below 0 or above 255: built without `-O`, the running program stops with overflow. Pick a type wide enough, or check before you subtract.

## next
Next, ownership: the one idea Rust adds to all you know.
