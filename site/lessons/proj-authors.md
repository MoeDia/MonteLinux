---
id: proj-authors
title: Project: the authors, live
part: programming
order: 1100
minutes: 25
needs: [htmx-fastapi, proj-shelfpage]
---
## idea
Nothing new here. Your shelf page gets a live part: its authors, counted by the database each time the page opens.

Build it in four pieces, and look after each one.

- The question: in SQL, each author with the number of their books and the pages of all of them, the most pages first.
- The answer: a second function in `app.py`, `authors()`, at `/authors`. It returns one list item for each author.
- The order: the new route goes above the `app.mount` line.
- The page: `shelf.html` loads htmx, and gets an empty list that asks `/authors` as the page loads.

The page stays plain HTML. The server sends the list items, and htmx puts them in place.

Why above the mount? Starlette, the router under FastAPI, tries the routes in the order they were made. The mount at `/` matches every path, so a route made after it is never reached.

```term route
one path of the app, such as /authors, and the function that answers it
```

The database does the counting with `GROUP BY`. Python only turns each row into one line of HTML, with the name escaped.

## example
A small table of books, a FastAPI app that counts them by author, and a request to it. Work in a fresh folder, so your real `app.py` stays untouched:

```bash
mkdir -p ~/code/try && cd ~/code/try
```

Save this as `demo.sql`:

```sql
DROP TABLE IF EXISTS demo_books;
CREATE TABLE demo_books (title text NOT NULL, author text NOT NULL);
INSERT INTO demo_books VALUES ('Kokoro', 'Natsume Soseki'), ('Botchan', 'Natsume Soseki'), ('The Tale of Genji', 'Murasaki Shikibu');
```

Save this as `app.py`:

```python
from html import escape

import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/authors", response_class=HTMLResponse)
def authors():
    items = []
    with psycopg.connect("host=/tmp") as conn:
        for name, count in conn.execute("SELECT author, count(*) FROM demo_books GROUP BY author ORDER BY author"):
            items.append(f"<li>{escape(name)}: {count}</li>")
    return "\n".join(items)
```

Load the table and start the server. The first run downloads the packages:

```bash
psql -q -f demo.sql
uv run --with fastapi --with uvicorn --with "psycopg[binary]" uvicorn app:app --port 8000
```

In a second terminal, ask it:

```bash
python3 -c 'import urllib.request; print(urllib.request.urlopen("http://localhost:8000/authors").read().decode())'
```
```output
<li>Murasaki Shikibu: 1</li>
<li>Natsume Soseki: 2</li>
```

Stop the server with Ctrl+C in its terminal.

## exercise
Press Super+Enter: a terminal opens. If `sudo sv status postgresql18` says down, type `sudo sv up postgresql18`. Type `cd ~/code/sql` and press Enter, then `nvim app.py`. First predict: if you wrote the new route under `app.mount("/", ...)`, what would `/authors` answer?

- Piece 1: under `query`, write a second string, `by_author`. Select `a.name`, `count(*)` and `sum(b.pages)` from `shelf.authors a`, joined to `shelf.books b` on `b.author_id = a.id`. Group by `a.name`, and order by `sum(b.pages)`, the most pages first.
- Piece 2 and 3: above the `app.mount` line, write `authors()` under `@app.get("/authors", response_class=HTMLResponse)`. Loop over the rows. Make an item like `<li>Natsume Soseki: 1 book, 248 pages</li>`, and write books for more than one. Escape the name. Save with `:wq`.
- Piece 4: type `nvim ../site/shelf.html`. In the head, copy the htmx script line from `index.html`. In `main`, before the first article, add `<ul id="authors" hx-get="/authors" hx-trigger="load"></ul>`. Save.

Start the app with `uv run --with fastapi --with uvicorn --with "psycopg[binary]" uvicorn app:app --port 8000` and open `http://localhost:8000/shelf.html` in Firefox.

```hint
Routes are tried in the order they were made. The mount at / takes every path that reaches it first.
```

```answer
Under the mount, /authors answers 404: the static files have no file of that name.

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

by_author = """
SELECT a.name, count(*), sum(b.pages)
FROM shelf.authors a
JOIN shelf.books b ON b.author_id = a.id
GROUP BY a.name
ORDER BY sum(b.pages) DESC
"""


@app.get("/books", response_class=HTMLResponse)
def books():
    items = []
    with psycopg.connect("host=/tmp") as conn:
        for book_id, title, author, percent in conn.execute(query):
            done = "not started" if percent is None else f"{percent} %"
            items.append(f"<li>{escape(title)}, {escape(author)}: {done}</li>")
    return "\n".join(items)


@app.get("/authors", response_class=HTMLResponse)
def authors():
    items = []
    with psycopg.connect("host=/tmp") as conn:
        for name, count, pages in conn.execute(by_author):
            word = "book" if count == 1 else "books"
            items.append(f"<li>{escape(name)}: {count} {word}, {pages} pages</li>")
    return "\n".join(items)


app.mount("/", StaticFiles(directory="../site", html=True))

In shelf.html, after the shelf.css link, the same htmx script line as in index.html; and as the first line inside <main class="shelf">:
<ul id="authors" hx-get="/authors" hx-trigger="load"></ul>

With the bookshelf from the SQL lessons, the list reads:
Murasaki Shikibu: 1 book, 970 pages
Natsume Soseki: 1 book, 248 pages
Yukio Mishima: 1 book, 175 pages

To see the routes in the order the router tries them:
grep -n -e '@app' -e 'app.mount' app.py

The list sits inside the grid as one more card. The authors are not a book, so a section of their own above main reads better.
```

## quiz
```quiz
q: In which order does the router try the routes?
a: the order they were made
```
```quiz
q: Which attribute makes the list ask as the page opens?
a: hx-trigger, with the value load
```
```quiz
q: Which clause makes one row for each author?
a: GROUP BY
```

## mistakes
- Writing the new route under `app.mount`: `/authors` answers 404, and the list stays empty. Put every route above the mount.
- Putting the name into the f-string without `escape`: an author whose name holds a `<` breaks the page. Escape everything that comes from the database.
- Selecting `b.title` as well: PostgreSQL refuses a column that is neither grouped nor counted. Select only `a.name` and the counts.

## next
Next, you measure the site: its bytes, its requests, its contrast, and whether the keys alone can use it.
