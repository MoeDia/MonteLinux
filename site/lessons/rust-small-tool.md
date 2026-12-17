---
id: rust-small-tool
title: A small tool in Rust
part: programming
order: 1370
minutes: 25
needs: [rust-errors]
---
## idea
The word counter from the Python lessons, again in Rust. `std::fs::read_to_string(path)` reads a whole file. It gives a `Result`: a missing file is an `Err` you handle, not a crash. A `match` gives a value too, here kept in `text`:

```rust
let text = match std::fs::read_to_string(path) {
    Ok(t) => t,
    Err(_) => return Vec::new(),
};
```

The `;` after its `}` ends the `let`. `return` ends the function early and hands back an empty list. `text.split_whitespace()` walks the words.

The counts live in a `Vec` of pairs, such as `("red", 3)`. A `Vec` keeps the order you pushed, so red, blue, green print in the order first seen.

```term Vec
a list of values of one type that can grow; Vec::new() is empty, .push(x) adds x at the end
```

`counts.iter_mut().find(|p| p.0 == word)` looks for the pair of `word`. It gives an `Option`. `iter_mut` lends each pair with `&mut`. `Some(p)` is that pair, yours to change: `p.1 += 1`. `None` means a new word: push it with 1.

```term mutable borrow
lending with &mut: the borrower may change the value; only one such borrow at a time
```
```term closure
a small function without a name, such as |p| p.0 == word: p goes in, the test comes out
```

The pair keeps its word after the text is gone. So it must own it: `word.to_string()` makes a `String` of its own. A second `let` with the same name makes a new variable and hides the old one.

## example
A file read, its words counted, and a missing file handled. Make `words.txt` with `printf 'red blue red\n' > words.txt`, then:

```rust
fn main() {
    for path in ["words.txt", "none.txt"] {
        match std::fs::read_to_string(path) {
            Ok(text) => println!("{path}: {} words", text.split_whitespace().count()),
            Err(e) => println!("{path}: {e}"),
        }
    }
}
```
```output
words.txt: 3 words
none.txt: No such file or directory (os error 2)
```

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust` and press Enter. Make the words:

```bash
printf 'red blue red green blue red\n' > words.txt
```

Type `nvim count.rs`, press Enter, then `i`. Write `fn count(path: &str) -> Vec<(String, usize)>`. First the `let text = match` from the idea. Then a `mut counts`, empty. For each word, the `find` and its `match` from the idea. Last line: `counts`, without `;`. In `main`, for `p` in `count("words.txt")`, print `p.0` and `p.1` as `red 3`. Then print `count("none.txt").len()`. Save, then run `rustc count.rs && ./count`. You should see `red 3`, `blue 2`, `green 1`, then `0`.

Then predict: with `Red red` in `words.txt`, how many pairs print? Make `count` treat `Red` and `red` as one word.

```hint
word.to_lowercase() gives a new String. Put it in a new let on the line before the find.
```

```answer
fn count(path: &str) -> Vec<(String, usize)> {
    let text = match std::fs::read_to_string(path) {
        Ok(t) => t,
        Err(_) => return Vec::new(),
    };
    let mut counts: Vec<(String, usize)> = Vec::new();
    for word in text.split_whitespace() {
        match counts.iter_mut().find(|p| p.0 == word) {
            Some(p) => p.1 += 1,
            None => counts.push((word.to_string(), 1)),
        }
    }
    counts
}

fn main() {
    for p in count("words.txt") {
        println!("{} {}", p.0, p.1);
    }
    println!("{}", count("none.txt").len());
}

The match on read_to_string is the Rust twin of Python's try; the Err arm returns early with an empty Vec.

With "Red red", two pairs print: Red 1 and red 1. To join them, add this line first inside the for loop:
    let word = word.to_lowercase();
Then it prints red 2.
```

## quiz
```quiz
q: What does std::fs::read_to_string give back?
a: A Result: Ok with the text, or Err with why.
```
```quiz
q: Why does the Vec keep word.to_string() and not word?
a: The pair must own its word; word only borrows from text.
```
```quiz
q: In |p| p.0 == word, what is p.0?
a: The first value of the pair: its word.
```

## mistakes
- `read_to_string(path).unwrap()`: a missing file panics instead of giving an empty `Vec`. Match it.
- Pushing `word` without `.to_string()`: rustc says mismatched types, expected `String`, found `&str`. Make an owned copy.
- A `;` after the last line `counts`: the function then gives back nothing, and rustc says mismatched types. Leave the `;` off.

## next
Next: a first terminal app in Rust, with ratatui.
