---
id: proj-sitecheck
title: Project: the site check in a window
part: programming
order: 1150
minutes: 25
needs: [textual-widgets, web-publish]
---
## idea
Nothing new here. You build one small tool from what you know. It checks your published site, `~/code/public`, and shows the answer in a Textual window in the desktop's colours.

Build it in two files and four pieces, and run after each one.

- `sitecheck.py`: a function `check(folder)`. It gives back four things: how many files, their bytes, the largest one's name, and a list of missing links.
- The same file, run alone, prints them.
- `site_tui.py`: a Textual app that imports `check` and shows two lines.
- Its CSS: the screen on the desktop's ground, the links line muted, and red only when a link is missing.

Why two files? `check` knows nothing of screens. Any program can import it: the window, a test, or a script. Only `site_tui.py` needs Textual.

```term key function
max(items, key=f) compares f(item) for each item, and gives back the item itself
```

The bytes are the page speed you measured before: fewer bytes, a faster page. The window runs `check` once, in `compose`, before anything is drawn.

## example
A tiny site of two pages, made by the program itself. It counts the files and their bytes, then looks for every file a page names.

```python
import re
from pathlib import Path

site = Path("tiny")
site.mkdir(exist_ok=True)
(site / "index.html").write_text('<a href="log.html">Log</a> <img src="seal.svg" alt="My red seal">')
(site / "log.html").write_text('<a href="index.html">Home</a>')

files = sorted(p for p in site.iterdir() if p.is_file())
print(len(files), "files,", sum(p.stat().st_size for p in files), "bytes")
for page in files:
    for ref in re.findall(r'(?:href|src)="([^"]+)"', page.read_text()):
        if not (site / ref).exists():
            print("missing:", page.name, ref)
```

Saved as `tiny.py` in `~/code/python` and run with `python3 tiny.py`:

```output
2 files, 94 bytes
missing: index.html seal.svg
```

## exercise
Press Super+Enter: a terminal opens. Type `cd ~/code/python`, then `nvim sitecheck.py`.

- Piece 1: write `def size(path):` that returns `path.stat().st_size`. Then write `def check(folder):`. Make `folder` a `Path`, and collect the files, sorted, as the example does. Add up their sizes. Find the largest with `max(files, key=size)`. Loop over each `.html` page's `href` and `src`, and keep `"page: ref"` for each one that is missing. Return the four values.
- Piece 2: under `if __name__ == "__main__":`, print one line like `6 files, 51 KB, the largest htmx.min.js`, then each missing link. Save with `:w`, and in a second terminal run `python3 sitecheck.py`.
- Piece 3: type `:e site_tui.py`. Write an App, as in the Textual lessons, that imports `check` from `sitecheck`. Its `compose` yields two Statics: the first line, and the missing links or `no missing links`, with `id="links"`. Give that Static `classes="bad"` only when links are missing.
- Piece 4: in its CSS, the `Screen` black with `#cccccc` text, `#links` muted `#8f8f8f`, and `#links.bad` red `#f58e84`. Save with `:wq`, run `uv run --with textual site_tui.py`, and leave with Ctrl+Q.

Last, break it on purpose: delete `~/code/public/seal.svg`, run both files, then rebuild with `publish.py`. Did either of your two files need a change to notice?

```hint
The key function tells max what to compare: here each file's size, not its name. Pass size itself, with no brackets.
```

```answer
sitecheck.py:

import re
from pathlib import Path


def size(path):
    return path.stat().st_size


def check(folder):
    folder = Path(folder)
    files = sorted(p for p in folder.iterdir() if p.is_file())
    total = sum(size(p) for p in files)
    largest = max(files, key=size)
    missing = []
    for page in sorted(folder.glob("*.html")):
        for ref in re.findall(r'(?:href|src)="([^"]+)"', page.read_text()):
            if not (folder / ref).exists():
                missing.append(f"{page.name}: {ref}")
    return len(files), total, largest.name, missing


if __name__ == "__main__":
    count, total, largest, missing = check("../public")
    print(f"{count} files, {total // 1024} KB, the largest {largest}")
    for line in missing:
        print("missing:", line)

site_tui.py:

from textual.app import App
from textual.widgets import Static

from sitecheck import check


class SiteCheck(App):
    CSS = """
    Screen { background: #000000; color: #cccccc; }
    #links { color: #8f8f8f; }
    #links.bad { color: #f58e84; }
    """

    def compose(self):
        count, total, largest, missing = check("../public")
        yield Static(f"{count} files, {total // 1024} KB, the largest {largest}")
        yield Static("\n".join(missing) or "no missing links", id="links", classes="bad" if missing else "")


if __name__ == "__main__":
    SiteCheck().run()

With seal.svg gone, both show index.html: seal.svg, the window in red. sitecheck.py and site_tui.py needed no change: they only show what is in the folder.
```

## quiz
```quiz
q: What does key= tell max to compare?
a: each file's size
```
```quiz
q: Which file can run without Textual?
a: sitecheck.py
```
```quiz
q: Which method of the app calls check?
a: compose
```

## mistakes
- `max(files)` without `key`: it compares names, and gives the last name in the alphabet. Pass `key=size`.
- Importing textual in `sitecheck.py`: then the plain print needs Textual too. Keep the screen in `site_tui.py`.
- Calling `check` in code that runs on every redraw: it reads the disk each time. Once, in `compose`, is enough.

## next
Next, Rust's variables and types, and why a value cannot change unless you say so.
