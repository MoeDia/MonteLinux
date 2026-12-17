---
id: web-publish
title: Your site as plain files
part: programming
order: 1120
minutes: 25
needs: [web-speed-a11y]
---
## idea
To put a site online you need a host, a server that hands out files. The simplest and safest kind is static: it serves a folder as it is and runs none of your code, so there is no code of yours to attack.

```term static host
a server that hands out a folder's files as they are and runs no code of yours
```

Your site has one part that needs code: the reading list. htmx asks `/books`, and FastAPI answers from your database. On a static host `/books` is a 404, and the list stays empty.

So you publish a copy. A small script copies the site into `~/code/public` and writes the list in, as plain `li` lines, on the day you run it. The list is then a dated record, true as of that day.

```term build
the step that makes the folder you publish from the folder you work in
```

The script names the files it copies, one by one. A copy of the whole folder would take what you never meant to publish: a backup, a note, a test page. What goes online is public for good.

The loop in the example checks a folder before it leaves. `grep` finds every `href`, `src` and `hx-get`; `cut` keeps what is between the quotes. `[[ -e $ref ]]` asks whether that file is there; `||` runs `echo` only when it is not. A ref that starts with `/` is looked for at the computer's root, so the loop reports `/books`, as a static host would.

```term link check
asking for every file a page names; a missing one is a broken link
```

Where the folder goes is your own decision. Any web server can serve it, and git hosts offer pages that serve a repository's files. This PC puts nothing online for you.

## example
A small site with one broken link. The loop asks for every file the pages name and reports what is not there.

```bash
mkdir -p ~/code/try && cd ~/code/try
echo '<a href="log.html">Log</a> <img src="seal.svg" alt="My red seal">' > index.html
echo '<a href="index.html">Home</a>' > log.html
for ref in $(grep -oh -E '(href|src|hx-get)="[^"]*"' *.html | cut -d '"' -f 2 | sort -u); do
  [[ -e $ref ]] || echo "missing: $ref"
done
```
```output
missing: seal.svg
```

## exercise
Write `publish.py`, which makes `~/code/public` from your site.

Press Super+Enter: a terminal opens. First run the example's loop in `~/code/site` and predict what it prints for your site.

Then type `cd ~/code/sql`, and `nvim publish.py`. Import `shutil`, `Path` from `pathlib`, and `books` from `app`. Make `../public` fresh: `shutil.rmtree` it with `ignore_errors=True`, then `mkdir` it. Copy the six files the site needs: `index.html`, `log.html`, `style.css`, `main.js`, `seal.svg` and `htmx.min.js`. Read the copied `index.html`, replace the empty `ul` that asks `/books` with one that holds `books()`, and write it back. Save and quit with `:wq`.

If `sudo sv status postgresql18` says down, type `sudo sv up postgresql18`. Run it with `uv run --with fastapi --with "psycopg[binary]" python3 publish.py`. Type `cd ../public` and run the loop there: it prints nothing now.

Then serve the folder as a static host would: stop uvicorn if it runs, type `python3 -m http.server 8000 -d ~/code/public`, and open `http://localhost:8000` in Firefox. Stop it with Ctrl+C.

```term shutil
Python's file tools: copy copies a file, rmtree removes a folder and all inside it
```

```hint
public = Path("../public"); for name in [...]: shutil.copy(Path("../site") / name, public / name). The empty list reads '<ul id="books" hx-get="/books" hx-trigger="load"></ul>'. read_text and write_text read and write a whole file.
```

```answer
In ~/code/site the loop prints one line: missing: /books. Everything else the pages name is in the folder.

publish.py:

import shutil
from pathlib import Path

from app import books

site, public = Path("../site"), Path("../public")
shutil.rmtree(public, ignore_errors=True)
public.mkdir()
for name in ["index.html", "log.html", "style.css", "main.js", "seal.svg", "htmx.min.js"]:
    shutil.copy(site / name, public / name)

index = public / "index.html"
empty = '<ul id="books" hx-get="/books" hx-trigger="load"></ul>'
index.write_text(index.read_text().replace(empty, f'<ul id="books">\n{books()}\n</ul>'))

Served by http.server, the reading list is there as plain lines, and no request for /books is made.

To date the copy, add from datetime import date at the top, and end with:
text = index.read_text().replace(empty, f'<ul id="books">\n{books()}\n</ul>')
text = text.replace('<footer>', f'<footer>\n    <p>Published {date.today()}.</p>')
index.write_text(text)
```

## quiz
```quiz
q: Which kind of host serves files as they are and runs no code?
a: a static host
```
```quiz
q: Fill the gap: [[ ___ $ref ]] asks whether a file is there.
a: -e
```
```quiz
q: Which folder does publish.py make?
a: ~/code/public
```

## mistakes
- Publishing `~/code/site` as it is: the reading list stays empty, because `/books` is a 404. Publish the built copy.
- Copying the whole folder: whatever else lies there goes online too. Name the files.
- An absolute link like `/log.html`: on a host that serves you under `/yourname/`, it points outside your site. Write `log.html`.

## next
Next, you draw an app of your own in the terminal, with Textual.
