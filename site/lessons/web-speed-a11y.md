---
id: web-speed-a11y
title: Light and open to all, measured
part: programming
order: 1110
minutes: 25
needs: [htmx-fastapi]
---
## idea
A page is good when it comes fast and everyone can read and use it. Both can be measured, so measure them; never guess.

Speed is bytes and requests. Every file the page names is one more request, and every byte has to travel. A web font is both: one more file, and text may wait for it. Your site uses the reader's own font. Firefox shows the requests: press F12, then the Network tab.

```term request
the browser asking the server for one file; a page plus each file it names
```

Contrast is how far text stands from its background, from 1:1, the same colour, to 21:1, black on white. WCAG asks 4.5:1 for text (level AA), 7:1 for the best (AAA), and 3:1 for large text and the lines of a control. The ratio is never rounded: 4.48 fails 4.5.

```term WCAG
the Web Content Accessibility Guidelines, the W3C's rules for pages everyone can use; 2.2 is current
```
```term contrast ratio
(L1 + 0.05) / (L2 + 0.05): the lighter colour's luminance over the darker's
```
```term luminance
how much light a colour gives, from 0, black, to 1, white
```

Screens store colour bent, with more numbers for the dark tones the eye tells apart best. The `** 2.4` in the example bends it back to real light. The weights 0.2126, 0.7152 and 0.0722 are how bright the eye finds red, green and blue.

Keys: some readers never touch a mouse. Tab moves to the next link or button, Shift+Tab back, Enter follows a link. Whatever has the keys must show it, and `:focus-visible` styles exactly that. A click never shows it, so the ring appears only for keys.

```term outline
a line drawn around an element, outside its box; it takes no room, so nothing moves
```

Firefox can check a page too: F12, then the Accessibility tab, and Check for issues, Contrast.

## example
WCAG's formula, in Python: each colour's light, then their ratio.

```python
def luminance(hex_colour):
    rgb = [int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    light, dark = sorted([luminance(a), luminance(b)], reverse=True)
    return (light + 0.05) / (dark + 0.05)


print(f"{contrast('000000', 'ffffff'):.2f}:1")
print(f"{contrast('777777', 'ffffff'):.2f}:1")
```
```output
21.00:1
4.48:1
```

`f"{ratio:.2f}"` writes a number with two decimals: 4.4789 as 4.48.

## exercise
Write `contrast.py`, a tool that grades any two colours.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/python && cd ~/code/python`, then `nvim contrast.py`. Write the example's two functions. Below them, read two colours from `sys.argv` and print the ratio with two decimals, then AAA, AA, AA large or fails. Test from the highest. Save and quit with `:wq`.

Your site's colours are at the top of `~/code/site/style.css`. Type them without the `#`, since `#` starts a comment in bash. Ink on paper: `python3 contrast.py 3b3228 f2e8d5`. Seal on paper: `python3 contrast.py a8322d f2e8d5`. Then the grey from the example: `python3 contrast.py 777777 ffffff`.

Last, add this rule at the end of `~/code/site/style.css`, reload the page, click beside the text and press Tab until the red ring shows on Home:

```text
:focus-visible {
  outline: 3px solid var(--accent);
  outline-offset: 2px;
}
```

```hint
import sys at the top, then ratio = contrast(sys.argv[1], sys.argv[2]), then if ratio >= 7, elif >= 4.5, elif >= 3, else.
```

```answer
contrast.py:

import sys


def luminance(hex_colour):
    rgb = [int(hex_colour[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    light, dark = sorted([luminance(a), luminance(b)], reverse=True)
    return (light + 0.05) / (dark + 0.05)


ratio = contrast(sys.argv[1], sys.argv[2])
if ratio >= 7:
    grade = "AAA"
elif ratio >= 4.5:
    grade = "AA"
elif ratio >= 3:
    grade = "AA large"
else:
    grade = "fails"
print(f"{ratio:.2f}:1 {grade}")

The three runs print:
10.33:1 AAA
5.47:1 AA
4.48:1 AA large

The seal on paper is AA for text, and more than 3:1, so it is strong enough for the focus ring.
```

## quiz
```quiz
q: Fill the gap: WCAG asks ___:1 for normal text at level AA.
a: 4.5
```
```quiz
q: Which pseudo-class styles what has the keys, but not what was clicked?
a: :focus-visible
```
```quiz
q: Which key moves to the next link or button?
a: Tab
```

## mistakes
- Rounding before you compare: 4.48 shown as 4.5 still fails AA. Compare the full number, round only when you print.
- `outline: none` on links to look clean: keyboard readers lose their place. Keep a ring, or draw a better one.
- A web font for the title alone: one more request, and the title may wait for it. Use the reader's font.

## next
Next, you turn your site into a folder of plain files, checked, ready to go online.
