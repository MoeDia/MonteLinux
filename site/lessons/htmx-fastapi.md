---
id: htmx-fastapi
title: Your server answers htmx
part: programming
order: 1090
minutes: 30
needs: [htmx-first, sql-bookshelf]
---
## idea
FastAPI turns Python functions into a web server's answers. `app = FastAPI()` makes the app. `@app.get("/books")` above a function says: a GET for `/books` runs it, and what it returns is the answer.

```term FastAPI
a Python library: each function marked with `@app.get` or `@app.post` answers one path.
```

```term decorator
a line starting with @ above a def; it hands the function to something, here to the app.
```

uvicorn is the server that runs the app: `uvicorn app:app` means the file `app.py`, the name `app` in it. It listens on port 8000 until you press `Ctrl+C`.

`response_class=HTMLResponse` sends the string as HTML, not as JSON. The answer is a part of a page, made for htmx to swap in. `escape` from Python's `html` module turns `<`, `>`, `&` and quotes into text, as textContent does in the browser: no title can become an element, so no XSS.

`StaticFiles` makes the app serve a folder's files too: your pages, `style.css`, `htmx.min.js`. Mounted at `/`, it answers whatever no function does, so put it last:

```python
app.mount("/", StaticFiles(directory="../web", html=True))
```

```term StaticFiles
serves a folder's files as they are; `html=True` answers `/` with index.html.
```

The app lives in its own folder, beside the site, not in it. StaticFiles hands out every file in its folder, and your code should not be one of them.

A request that changes something on the server is a POST, and htmx sends one with `hx-post`. A GET only reads; a browser may send it again by itself.

## example
The bookshelf database from the SQL lessons must be running. Find the service's name and its state:

```bash
/bin/ls /etc/sv | grep postgres
sudo sv status postgresql18
```

If it says `down` or `fail`, or the name differs, follow the SQL lessons to start it. Then make a project for the server and add its packages with uv:

```bash
mkdir -p ~/code/shelf-server && cd ~/code/shelf-server
uv init --bare
uv add fastapi uvicorn "psycopg[binary]"
```

Write `app.py`:

```python
from html import escape

import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/books", response_class=HTMLResponse)
def books():
    items = []
    with psycopg.connect() as conn:
        for (title,) in conn.execute("SELECT title FROM shelf.books ORDER BY title"):
            items.append(f"<li>{escape(title)}</li>")
    return "\n".join(items)
```

Stop any `python3 -m http.server` still on port 8000 with `Ctrl+C`. Run the app in one terminal, and ask it from another:

```bash
uv run uvicorn app:app
python3 -c "import urllib.request as u; print(u.urlopen('http://localhost:8000/books').read().decode())"
```

```output
<li>Kokoro</li>
<li>Musashi</li>
<li>Snow Country</li>
```

## exercise
Make the server send your reading list, and the site ask for it.

- In `app.py`, put the query from `progress.py` (the SQL lessons) in a string in three quotes: each book's id, title, author and percent, with a LEFT JOIN to `shelf.reads` so a book with no reads stays.
- Make `books()` return an li per book, like `<li>Kokoro, Natsume Soseki: 50 %</li>`, or `not started` when the percent is None. Escape the title and the author.
- Import `StaticFiles` from `fastapi.staticfiles` and add the mount line from the idea at the end.
- In `~/code/web/index.html`, give the list `hx-get="/books" hx-trigger="load"`.
- In `~/code/web/main.js`, delete from the line `const response = await fetch` to the end. Delete `books.json`: the database is the truth now.

Stop uvicorn with `Ctrl+C`, start it again, and open `http://localhost:8000`. Guess first: what does Snow Country say?

```hint
A book with no reads has no max(page), so its percent is NULL in SQL and None in Python.
```

```answer
app.py:

from html import escape

import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

query = """
SELECT b.id, b.title, a.name, max(r.page) * 100 / b.pages
FROM shelf.books b
JOIN shelf.authors a ON a.id = b.author_id
LEFT JOIN shelf.reads r ON r.book_id = b.id
GROUP BY b.id, b.title, a.name, b.pages
ORDER BY b.title
"""


@app.get("/books", response_class=HTMLResponse)
def books():
    items = []
    with psycopg.connect() as conn:
        for book_id, title, author, percent in conn.execute(query):
            done = "not started" if percent is None else f"{percent} %"
            items.append(f"<li>{escape(title)}, {escape(author)}: {done}</li>")
    return "\n".join(items)


app.mount("/", StaticFiles(directory="../web", html=True))

In index.html:

    <ul id="books" hx-get="/books" hx-trigger="load"></ul>

Snow Country says "not started". The page came from FastAPI, the list from your database.
```

## quiz
```quiz
q: Fill the gap: `@app.___("/books")` answers a GET for `/books`.
a: `get`
```

```quiz
q: Which htmx attribute sends a request that changes something?
a: `hx-post`
```

```quiz
q: Which function turns `<` into text before it goes into HTML?
a: `escape`, from Python's `html` module.
```

## mistakes
- The mount line above `@app.get`: StaticFiles answers `/books` first, with a 404. Mount last.
- "address already in use": another server still runs on port 8000, often `python3 -m http.server`. Stop it with `Ctrl+C` in its terminal.
- A title put into the li without `escape`: a book named `<b>` turns the rest of the list bold, and a worse title could run a script.
- Running `uvicorn` without `uv run`: the shell may not find it, or finds one without your packages. Run it inside the project with `uv run`.

## next
Next: a project where the authors on the page are counted live by the database.
