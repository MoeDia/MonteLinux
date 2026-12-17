---
id: ratatui-first-app
title: A first ratatui app
part: programming
order: 1440
minutes: 15
needs: [rust-small-tool]
---
## idea
A terminal screen is a grid of cells. ratatui draws on that grid for you, with colours, borders and the keyboard. You draw the whole screen, a frame, each time around a loop. ratatui compares the frame with the last one and sends only the cells that changed.

```term ratatui
a Rust crate that draws terminal apps: you describe each frame, it updates the screen
```
```term crate
a Rust package of code that other programs can use
```
```term cargo
Rust's tool that fetches crates, builds a project and runs it
```

Many terminal tools are drawn this way. The loop is the whole app, in three steps: draw the frame, wait for a key, decide what to do. `loop { }` goes round until `break`; `break Ok(())` ends it with an `Ok` that holds nothing.

`use` brings in a name from a crate, as Python's `import` does. Drawing and reading keys can fail, so each gives a `Result`.

```term ? operator
? after a call: Ok(value) becomes the value; an Err ends the function, which gives back that Err
```

`ratatui::run` switches the terminal to raw mode, so each key arrives at once, without Enter. It switches back when the loop ends.

Compare Textual: there you yield widgets once, and it keeps and redraws them. In ratatui you draw the whole frame each time round, and your own loop reads the keys and decides when to stop.

## example
The grid idea without any crate. `vec![' '; 11]` is a Vec of 11 spaces. `chars()` walks the letters, and `enumerate()` numbers them from 0. `collect()` joins a row into one String.

```rust
fn main() {
    let mut frame = vec![vec![' '; 11]; 3];
    for (i, c) in "hello world".chars().enumerate() {
        frame[1][i] = c;
    }
    for row in &frame {
        println!("[{}]", row.iter().collect::<String>());
    }
}
```
```output
[           ]
[hello world]
[           ]
```

Rows and columns count from 0, from the top left: the `h` is on row 1, column 0.

## exercise
Press Super+Enter: a terminal opens. Make a cargo project and add ratatui. `cargo add` needs the internet the first time.

```bash
mkdir -p ~/code/rust && cd ~/code/rust
cargo new tui
cd tui
cargo add ratatui
```

Type `nvim src/main.rs` and press Enter. Type `ggdG` to clear the file, then `i`. Type these lines:

```rust
use ratatui::crossterm::event;
use ratatui::widgets::Paragraph;

fn main() -> std::io::Result<()> {
    ratatui::run(|terminal| {
        loop {
            terminal.draw(|frame| {
                frame.render_widget(Paragraph::new("hello world"), frame.area());
            })?;
            if event::read()?.is_key_press() {
                break Ok(());
            }
        }
    })
}
```

Press Esc, type `:wq` and press Enter. Type `cargo run` and press Enter. The first time, cargo fetches and builds some seventy crates. You see `hello world` at the top left. Press any key to leave.

Now give it a border: change the `use` line to `use ratatui::widgets::{Block, Paragraph};` and the paragraph to `Paragraph::new("hello world").block(Block::bordered())`. Run it again. Where does the word sit now, and why?

```hint
A border takes up cells too. Which ones?
```

```answer
With the border, one cell on every side belongs to the line. So the word moves one cell right and one cell down, inside the box.

The changed lines:
    use ratatui::widgets::{Block, Paragraph};
    ...
    frame.render_widget(Paragraph::new("hello world").block(Block::bordered()), frame.area());

If a command fails, read its last lines: cargo names the file and line. If ratatui's names differ in the version cargo fetched, check its docs: https://docs.rs/ratatui
```

## quiz
```quiz
q: Which tool fetches crates and builds a Rust project?
a: cargo
```
```quiz
q: What does ratatui send to the terminal, the whole frame or only the changed cells?
a: Only the changed cells.
```
```quiz
q: Which call waits for a key?
a: event::read
```

## mistakes
- Leaving out the `?` after `draw`: rustc warns of an unused `Result`, and a drawing error goes unseen. Add the `?`.
- Forgetting the `break`: with no way out of the loop, only closing the terminal stops the app. Break on a key press.
- Writing `use ratatui` without `cargo add ratatui`: rustc cannot find crate `ratatui`. Add the crate first.

## next
Next: projects, starting with the captures tool: tests, code and a README, each its own commit.
