---
id: textual-first-app
title: A first Textual app
part: programming
order: 1130
minutes: 15
needs: [web-publish]
---
## idea
Your terminal can show more than lines of text. It can show a whole app, with colours, keys and a mouse.

```term Textual
a Python library that draws apps in the terminal, in colour, with keys and a mouse
```
```term widget
one part of a Textual screen: a line of text, an input box, a button
```
```term Python class
a recipe for a kind of thing: class Hello(App) is an App with your changes added
```

Write `class Hello(App)`. Inside it, a method named `compose` says which widgets the screen holds, one `yield` for each. Textual calls `compose` once and draws what it finds, top to bottom, in the order you yield them.

```term self
a method's first name in its brackets: the value the method belongs to, here the app itself
```
```term yield
hands one value out of a function, then goes on from there for the next one
```

`run()` takes over the terminal. It sends the keys to the app, redraws when a widget changes, and gives the terminal back when you quit. The line `if __name__ == "__main__":` keeps `run()` from starting when other code only imports your app.

Textual is not part of Python. uv brings it for each run, kept apart from the PC's own Python. The first run downloads it, so it needs the internet once.

```term uv run --with
uv run --with textual FILE runs a Python file with that package, kept apart from the PC's Python
```

## example
Here the app runs with no screen (headless). A pilot acts in place of your hands: `look` has it leave the app with the Static's text, and `print` shows it.

```python
from textual.app import App
from textual.widgets import Static


class Hello(App):
    def compose(self):
        yield Static("hello, Textual")


def look(pilot):
    return pilot.exit(pilot.app.query_one(Static).content)


print(Hello().run(headless=True, auto_pilot=look))
```

Save it as `look.py` in `~/code/python` and run `uv run --with textual look.py`:

```output
hello, Textual
```

## exercise
Write `hello_tui.py`, a Textual app with a line of text and a footer, and run it.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python` and press Enter. Type `nvim hello_tui.py`, press `i`, and type the app: import `App` from `textual.app`, and `Footer` and `Static` from `textual.widgets`. Make `class HelloApp(App):` with a `compose` that yields `Static("hello, Textual")`, then `Footer()`. At the left edge, add `if __name__ == "__main__":` and under it `HelloApp().run()`.

Neovim's Python checker may mark the imports: it cannot see the packages uv brings. The app still runs. Press Esc, type `:wq`.

Type `uv run --with textual hello_tui.py`. Press Ctrl+Q to leave. Then predict: where would a second `yield Static("Ada")` appear? Add it under the first, and run again.

```hint
yield gives Textual one widget. Widgets stack from the top, in the order you yield them.
```

```answer
hello_tui.py:

from textual.app import App
from textual.widgets import Footer, Static


class HelloApp(App):
    def compose(self):
        yield Static("hello, Textual")
        yield Footer()


if __name__ == "__main__":
    HelloApp().run()

The screen shows hello, Textual at the top. The Footer is the bottom line; it lists keys, here ^p, which is Ctrl+P, for a palette of commands. A second yield Static("Ada") puts Ada under the first line, above the Footer.
```

## quiz
```quiz
q: Which method lists the widgets of a screen?
a: compose
```
```quiz
q: Which keyword hands one widget to Textual?
a: yield
```
```quiz
q: Which keys leave a Textual app?
a: Ctrl+Q
```

## mistakes
- Forgetting `self` in `def compose(self):`: Textual stops with compose() takes 0 positional arguments but 1 was given. Every method starts with `self`.
- Writing `return` for the first widget: `compose` ends there, and the screen stays almost empty. Use `yield` for each widget.
- Closing the window to leave: the terminal may be left in a muddle. Press Ctrl+Q, so Textual gives the terminal back clean.

## next
Next, more widgets, and the desktop's colours through Textual's CSS.
