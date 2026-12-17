---
id: proj-pagesleft
title: Project: pages left, in Rust
part: programming
order: 1360
minutes: 25
needs: [rust-errors]
---
## idea
Nothing new here. You build one small tool in Rust from what you know. It says how many pages are left in each book, and says plainly what is wrong with a bad line.

Build it in four pieces, and build and run after each one:

1. `number(text: &str) -> Option<i32>`, from the example.
2. `left(pages: &str, read: &str) -> Result<i32, String>`. It gives back the pages left, or an `Err` with the reason.
3. `main`: three books as tuples of a title, the pages and the pages read, as text. It matches each answer.
4. A running total, in a variable that changes: the pages still to go.

The two functions only borrow the text, with `&str`. `main` keeps it, so it can still print the title after the call.

`left` has three ways out: two early returns with an `Err`, and the `Ok` at the end. The match in `main` must name both `Ok` and `Err`, so no bad line slips through unseen.

```term tuple
a few values held together, written (a, b, c); t.0 is the first, t.1 the second
```

## example
Two pieces of text, read as page numbers. A function turns the parse's `Result` into an `Option`:

```rust
fn number(text: &str) -> Option<i32> {
    match text.parse::<i32>() {
        Ok(n) => Some(n),
        Err(_) => None,
    }
}

fn main() {
    for text in ["248", "9x7"] {
        match number(text) {
            Some(n) => println!("{} pages", n),
            None => println!("{} is not a number", text),
        }
    }
}
```
```output
248 pages
9x7 is not a number
```

## exercise
First predict: Spring Snow has 175 pages, and the line says 200 read. Should `left` answer a number, or an `Err`?

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/rust && cd ~/code/rust` and press Enter. Type `nvim left.rs`, press Enter, then `i`.

Pieces 1 and 2: copy `number` from the example. Write `left`: match `number(pages)`, keep `n` in `p`, or return `Err(String::from("pages is not a number"))`. Do the same for `read`, in `r`. If `r` is more than `p`, return `Err(String::from("read past the end"))`. Otherwise give back `Ok(p - r)`.

Pieces 3 and 4: in `main`, make `total`, a variable that changes, at 0. Loop over three tuples: `("Kokoro", "248", "124")`, `("Musashi", "970", "9x7")` and `("Spring Snow", "175", "200")`. Match `left(book.1, book.2)`. For `Ok(n)`, add `n` to `total` and print `Kokoro: 124 pages left`. For `Err(why)`, print the title and why. Last, print the total and `pages to go`. Save with Esc and `:wq`, then:

```bash
rustc left.rs && ./left
```

```hint
A read past the last page is not a number of pages left. left says why, and main decides what to print.
```

```answer
The prediction: an Err, "read past the end".

fn number(text: &str) -> Option<i32> {
    match text.parse::<i32>() {
        Ok(n) => Some(n),
        Err(_) => None,
    }
}

fn left(pages: &str, read: &str) -> Result<i32, String> {
    let p = match number(pages) {
        Some(n) => n,
        None => return Err(String::from("pages is not a number")),
    };
    let r = match number(read) {
        Some(n) => n,
        None => return Err(String::from("read is not a number")),
    };
    if r > p {
        return Err(String::from("read past the end"));
    }
    Ok(p - r)
}

fn main() {
    let mut total = 0;
    for book in [("Kokoro", "248", "124"), ("Musashi", "970", "9x7"), ("Spring Snow", "175", "200")] {
        match left(book.1, book.2) {
            Ok(n) => {
                total = total + n;
                println!("{}: {} pages left", book.0, n);
            }
            Err(why) => println!("{}: {}", book.0, why),
        }
    }
    println!("{} pages to go", total);
}

It prints:
Kokoro: 124 pages left
Musashi: read is not a number
Spring Snow: read past the end
124 pages to go
```

## quiz
```quiz
q: How many ways out does left have?
a: Three: two early returns with an Err, and the Ok at the end.
```
```quiz
q: left takes &str. Who still owns the text after the call?
a: main
```
```quiz
q: What does rustc say when total has no mut?
a: E0384: cannot assign twice to immutable variable
```

## mistakes
- Using `.unwrap()` on `number(read)`: the `9x7` line stops the whole program with a panic. Match it and return an `Err`.
- Forgetting the `Err` arm in `main`: rustc refuses a match that leaves a case out. Add the arm that prints why.
- Leaving out the `r > p` check: Spring Snow then prints -25 pages left. Check it before giving back `Ok`.

## next
Next: the word counter, rebuilt as a small tool in Rust that reads a file.
