---
id: rust-errors
title: Result and Option, errors as values
part: programming
order: 1350
minutes: 20
needs: [rust-ownership]
---
## idea
Rust has no exceptions. A step that can fail gives back a value that says how it went.

```term Result
Ok(value) when a step worked, Err(why) when it failed: what a step that can fail gives back
```
```term Option
Some(value), or None when there is nothing to give; Rust has no null
```

`text.parse::<i32>()` reads text as an `i32`. It gives a `Result`. You cannot use the number until you look inside, and `match` is how. It tries each case in turn and runs the first that fits.

```term match arm
one case of a match: a pattern such as Ok(n), then =>, then what to do when it fits
```

`rustc` checks that the arms cover every case. Python let you forget the `except`. Here, forgetting the `Err` arm does not build.

`["42", "ten"]` is a fixed list of two texts. The `for` line runs once for each, as in Python.

A function names what it gives back after `->`. Its last line, without a `;`, is the value it gives. `fn half(text: &str) -> Option<i32>` gives back `Some` number or `None`.

`if` gives a value as well: `if n > 0 { 1 } else { 2 }` is 1 or 2. And `%` is what is left over, as in Python: `7 % 2` is 1.

`.unwrap()` takes the value out without a match. On an `Err` it panics.

```term panic
Rust stopping the program on purpose, with a message and exit code 101
```

## example
Two pieces of text, read as numbers:

```rust
fn main() {
    for text in ["42", "ten"] {
        match text.parse::<i32>() {
            Ok(n) => println!("{text} is the number {n}"),
            Err(e) => println!("{text}: {e}"),
        }
    }
}
```
```output
42 is the number 42
ten: invalid digit found in string
```

Leave out the `Err` line and `rustc` stops with `error[E0004]: non-exhaustive patterns: Err(_) not covered`.

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust` and press Enter. Type `nvim err.rs`, press Enter, then `i`.

Write `fn half(text: &str) -> Option<i32>`. Inside, match `text.parse::<i32>()`. The `Ok(n)` arm gives `Some(n / 2)`, the `Err(_)` arm gives `None`. In `main`, for each of `"10"` and `"ten"`, match `half(t)`. Print `half is 5` for `Some(h)`, using `h`, and `none` for `None`. Press Esc, type `:wq` and press Enter. Run:

```bash
rustc err.rs && ./err
```

You should see `half is 5`, then `none`.

Then predict: what does `half("7")` give? Add `"7"` to the list and run it. Last, change `half` so an odd number gives `None` too.

```hint
/ between whole numbers drops the rest. An even n leaves n % 2 == 0.
```

```answer
fn half(text: &str) -> Option<i32> {
    match text.parse::<i32>() {
        Ok(n) => Some(n / 2),
        Err(_) => None,
    }
}

fn main() {
    for t in ["10", "ten"] {
        match half(t) {
            Some(h) => println!("half is {}", h),
            None => println!("none"),
        }
    }
}

half("7") gives Some(3): / between whole numbers drops the rest.
For odd numbers to give None, let the Ok arm choose:
    Ok(n) => if n % 2 == 0 { Some(n / 2) } else { None },
```

## quiz
```quiz
q: What are the two cases of a Result?
a: Ok(value) and Err(why)
```
```quiz
q: A match on an Option has only a Some arm. Does it build?
a: No: None is not covered.
```
```quiz
q: What does "ten".parse::<i32>().unwrap() do?
a: It panics: the program stops with exit code 101.
```

## mistakes
- `.unwrap()` where a failure is expected: the program panics on bad input. Use a `match` and handle the `Err`.
- `n / 2` where the function promised an `Option`: rustc says the types do not match. Write `Some(n / 2)`.
- A match that covers only `Ok`: it does not build. Add the `Err` arm, as rustc's `help:` line shows.

## next
Next: the word counter, rebuilt as a small tool in Rust.
