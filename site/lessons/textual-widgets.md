---
id: textual-widgets
title: Textual widgets in the desktop's colours
part: programming
order: 1140
minutes: 15
needs: [textual-first-app]
---
## idea
Widgets bring their own look. CSS changes it, with the same words you used for a web page.

```term Textual CSS
rules in a string called CSS: a widget's name, then braces holding colours and sizes
```

`Screen` is the whole window, so its background is the ground behind all the widgets. A widget's name, such as `Button`, picks every widget of that kind. Three double quotes open a Python string of many lines; three more close it.

```term hex colour
# and six digits, 0 to 9 and a to f: two each for red, green and blue; #ff0000 is pure red
```

The desktop on this PC uses few colours: a pitch black ground `#000000`, text `#cccccc`, muted text `#8f8f8f`, and one green, `#62b086`, that means "here": the window, the item or the button that has your keys. Red means something is wrong or live.

```term focus
the widget your keys go to; Tab moves it to the next widget
```

`Button:focus` picks a button only while it has the keys, like `:focus-visible` on a web page. Textual has CSS of its own for each widget, and your rules win over it. Its own focused button swaps its two colours; the desktop's way is quieter: the letters turn green, with no box behind them.

## example
An input box and a button on the desktop's ground. As before, `look` runs the app with no screen, leaves it with two colours, and `print` shows them.

```python
from textual.app import App
from textual.widgets import Button, Input


class Notes(App):
    CSS = """
    Screen { background: #000000; color: #cccccc; }
    Button { background: #000000; color: #cccccc; }
    """

    def compose(self):
        yield Input(placeholder="a note")
        yield Button("keep")


def look(pilot):
    screen = pilot.app.screen.styles.background.hex
    button = pilot.app.query_one(Button).styles.color.hex
    return pilot.exit(screen + "\n" + button)


print(Notes().run(headless=True, auto_pilot=look))
```

Saved as `look2.py` in `~/code/python` and run with `uv run --with textual look2.py`:

```output
#000000
#CCCCCC
```

## exercise
Write `notes_tui.py`: an input box and a button in the desktop's colours, where the widget with your keys shows green.

Press Super+Enter: a terminal opens. Type `cd ~/code/python`, then `nvim notes_tui.py`. Start from the example's class with only the `Screen` rule, and end the file with `if __name__ == "__main__":` and `Notes().run()`. Save, then run `uv run --with textual notes_tui.py`. Press Tab: the button gets your keys, and Textual swaps its colours. Press Ctrl+Q.

Now add three rules: `Button` on a black ground with `#cccccc` letters; `Button:focus` with green letters, bold, so the swap is gone; and `Input:focus` with a green border, `border: tall #62b086;`. Run it again and press Tab twice.

```hint
Textual's own focus style for a button is bold and reversed. text-style: bold; replaces it.
```

```answer
notes_tui.py:

from textual.app import App
from textual.widgets import Button, Input


class Notes(App):
    CSS = """
    Screen { background: #000000; color: #cccccc; }
    Button { background: #000000; color: #cccccc; }
    Button:focus { color: #62b086; text-style: bold; }
    Input:focus { border: tall #62b086; }
    """

    def compose(self):
        yield Input(placeholder="a note")
        yield Button("keep")


if __name__ == "__main__":
    Notes().run()

If nothing starts, Textual names the line of the CSS it could not read.
```

## quiz
```quiz
q: Which rule name colours the whole window?
a: Screen
```
```quiz
q: Which key hands your keys to the next widget?
a: Tab
```
```quiz
q: Which selector picks a button only while it has the keys?
a: Button:focus
```

## mistakes
- Writing `button` for `Button`: Textual stops with Expected selector and shows the line. Widget names start with a capital.
- No semicolon between two declarations: Textual stops and asks whether you forgot one. End each declaration with `;`.
- A colour without its `#`: Textual stops with Invalid value. Write `#62b086`.

## next
Next, a project: a check of your published site, shown in a Textual window.
