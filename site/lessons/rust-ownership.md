---
id: rust-ownership
title: Ownership, Rust's one big idea
part: programming
order: 1340
minutes: 19
needs: [rust-variables]
---
## idea
Every value in Rust has exactly one owner. The owner is the name that holds it.

```term String
Rust text that can grow, its letters on the heap; made with String::from("Emma")
```
```term owner
the one name that holds a value in Rust; when it goes away, the value is freed
```
```term scope
the part of a program where a name can be used; in Rust, from its let to the closing }
```

`let shelf = book;` gives the book away. Now `shelf` owns it, and Rust no longer lets you use `book`. That is a move.

```term move
handing a value to a new owner; the old name can no longer be used
```

To let someone only look, lend it with `&`. `show(&book)` is a borrow: `show` reads the book, and `main` still owns it afterwards.

```term borrow
lending a value with &: the borrower may look at it, the owner keeps it
```

When the owner's scope ends, at its closing `}`, Rust frees the value. Nobody runs behind you to clean up. The compiler checks every move before the program ever runs. It checks every borrow too: a borrow may not outlive its owner.

Why the rule? A String keeps three numbers on the stack (where the letters are, how many, how much room) and the letters on the heap. A move copies only the three numbers. If both names stayed usable, both would free the same letters. So the old name is forbidden.

Small numbers such as `i32` are copied, not moved. Copying four bytes costs almost nothing.

```term clone
a full second copy of a value, letters and all, with its own owner; written word.clone()
```

## example
A book, lent to a function to read, then given to the shelf:

```rust
fn show(title: &String) {
    println!("reading {title}");
}

fn main() {
    let book = String::from("Emma");
    show(&book);
    let shelf = book;
    println!("on the shelf: {shelf}");
}
```
```output
reading Emma
on the shelf: Emma
```

`show` only looked at the book. Then `shelf` took it for good. Add `println!("{book}");` as the last line and `rustc` refuses with `error[E0382]: borrow of moved value`, naming `book`.

## exercise
Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust` and press Enter. Type `nvim own.rs`, press Enter, then `i`.

Write a function `shout(s: &String)` that prints `s.to_uppercase()`. In `main`, let `word` be `String::from("ember")`. Call `shout(&word)`. Then let `other` be `word.clone()`. Print `other` and `word` on one line, a space between. Press Esc, type `:wq` and press Enter. Run:

```bash
rustc own.rs && ./own
```

You should see `EMBER`, then `ember ember`.

Then predict: this version does not build. Which two `&` signs make it print 5, then ember?

```rust
fn letters(s: String) -> usize {
    s.len()
}

fn main() {
    let word = String::from("ember");
    println!("{}", letters(word));
    println!("{word}");
}
```

```hint
letters only needs to look at word. In the example, & appears twice: in show's fn line and in the call.
```

```answer
fn shout(s: &String) {
    println!("{}", s.to_uppercase());
}

fn main() {
    let word = String::from("ember");
    shout(&word);
    let other = word.clone();
    println!("{} {}", other, word);
}

shout only borrows word, so main still owns it; the clone is a second, separate copy.

The fix for letters: fn letters(s: &String) -> usize, and letters(&word) in the call. letters(word.clone()) also builds, but it copies all the letters only to count them, so & is the better fix.
```

## quiz
```quiz
q: let x = String::from("a"); let y = x; Who owns the String now?
a: y
```
```quiz
q: What does the & in f(&s) do?
a: It lends s to f; the caller keeps it.
```
```quiz
q: let n = 3; let m = n; println!("{n}"); Does it compile, and why?
a: Yes: an i32 is copied, not moved.
```

## mistakes
- Using a name after it moved: rustc stops with E0382. Lend it with `&word` instead, or clone on purpose.
- Writing `&` in the call but not in the function's line, or the other way round: the types do not match. Both need it.
- Keeping a borrow after its owner's closing `}`: rustc says the owner "does not live long enough". Keep the owner alive as long as the borrow is used.
- Cloning everything to quiet the compiler: it builds, but each clone copies all the letters. Borrow when you only need to look.

## next
Next: errors in Rust, and how `Result` makes you handle a step that can fail.
