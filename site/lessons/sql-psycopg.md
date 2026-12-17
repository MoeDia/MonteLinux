---
id: sql-psycopg
title: "psycopg 3: PostgreSQL from Python, safely"
part: programming
order: 480
minutes: 25
needs: [sql-backups]
---
## idea
psycopg is the library Python uses to talk to PostgreSQL; version 3 is imported as `psycopg`. It is not part of Python, so uv brings it for each run: `uv run --with "psycopg[binary]" file.py`. The first run downloads it and needs the internet once; after that it comes from uv's cache.

`psycopg.connect("host=/tmp")` opens your own database, as plain `psql` does: the user and the database are your login name. The `host=/tmp` is the folder where the server's socket lives. Void's build keeps PostgreSQL's usual folder, `/tmp`. The binary package brings its own copy of libpq, the client library, and that copy may look somewhere else, so the lesson says it plainly. `psql -c 'SHOW unix_socket_directories'` shows the folder on your PC.

```term socket
a file through which two programs on one PC talk; psql reaches the server through one
```
```term %s
a placeholder in psycopg's SQL; the value comes from the tuple after the SQL
```

`conn.execute` runs a statement. A `SELECT` gives back rows, and each row is a tuple: its values in round brackets, in a fixed order. A `for` loop unpacks them; `fetchone()` gives just the first row.

Values never go into the SQL string with an f-string. They go in a tuple after it, one `%s` for each, and psycopg sends them apart from the SQL. A title like Ken's Diary then stays a title, quote and all, and nothing typed in can become SQL. Text that someone types and the database then runs as SQL is called SQL injection. One value is still a tuple: `(200,)`, with the comma.

The `with` block is one transaction. When it ends without an error, psycopg runs `COMMIT`; when an error leaves it, `ROLLBACK`. Then the connection is closed.

## example
Python opens the database, makes a table, puts two books in and asks for the long one. Save this as `~/code/sql/long.py`:

```python
import psycopg

with psycopg.connect("host=/tmp") as conn:
    conn.execute("DROP TABLE IF EXISTS wishlist")
    conn.execute("CREATE TABLE wishlist (title text PRIMARY KEY, pages int)")
    for title, pages in [("Kokoro", 248), ("Snow Country", 175)]:
        conn.execute("INSERT INTO wishlist VALUES (%s, %s)", (title, pages))
    for title, pages in conn.execute("SELECT title, pages FROM wishlist WHERE pages > %s", (200,)):
        print(title, pages)
```
```bash
cd ~/code/sql
uv run --with "psycopg[binary]" long.py
```
```output
Kokoro 248
```

## exercise
Write `wishlist.py`. It makes the `wishlist` table again and puts three books in with `%s`: Kokoro, 248 pages; Musashi, 970 pages; Hokusai's Fuji, 102 pages. It prints the number of books, then every book over 200 pages, longest first, each as `title: pages`.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter, then `nvim wishlist.py`. Neovim may say psycopg could not be resolved: uv brings it only when the file runs, so that is expected. Save, then run `uv run --with "psycopg[binary]" wishlist.py`.

Then predict: if the `INSERT` were built with an f-string, `f"INSERT INTO wishlist VALUES ('{title}', {pages})"`, what would Hokusai's Fuji do?

```hint
The count is one row with one value: conn.execute("SELECT count(*) FROM wishlist").fetchone()[0].
```

```answer
wishlist.py:

import psycopg

books = [("Kokoro", 248), ("Musashi", 970), ("Hokusai's Fuji", 102)]

with psycopg.connect("host=/tmp") as conn:
    conn.execute("DROP TABLE IF EXISTS wishlist")
    conn.execute("CREATE TABLE wishlist (title text PRIMARY KEY, pages int)")
    for title, pages in books:
        conn.execute("INSERT INTO wishlist VALUES (%s, %s)", (title, pages))
    print(conn.execute("SELECT count(*) FROM wishlist").fetchone()[0], "books")
    rows = conn.execute("SELECT title, pages FROM wishlist WHERE pages > %s ORDER BY pages DESC", (200,))
    for title, pages in rows:
        print(f"{title}: {pages}")

It prints:
3 books
Musashi: 970
Kokoro: 248

With the f-string, the quote in Hokusai's ends the SQL string early, and PostgreSQL stops with a syntax error at the s. The error leaves the with block, so psycopg rolls back everything in it, the DROP TABLE too. A title like x' OR 'x' = 'x in a SELECT is worse: it changes what the query means and finds every row. The placeholder sends the value on its own, so it is only ever data.
```

## quiz
```quiz
q: What stands for a value in psycopg's SQL?
a: %s
```
```quiz
q: Which word does psycopg run when a with block ends without an error?
a: COMMIT
```
```quiz
q: How is the one value 200 written as parameters?
a: (200,)
```

## mistakes
- Writing one value as `(200)`: it is only a number, and psycopg stops with a TypeError. Write `(200,)`.
- Using `%s` for a table or column name: PostgreSQL answers syntax error at or near "$1". A placeholder stands for a value only; write names in the SQL itself.
- Opening `conn = psycopg.connect("host=/tmp")` without a `with` block: nothing is kept until `conn.commit()`, so the rows are gone when the script ends. Use the `with` block, or call `conn.commit()`.
- Leaving out `host=/tmp` and getting "No such file or directory" about a socket: the library looked in another folder. Add `host=/tmp`, or the folder `SHOW unix_socket_directories` names.

## next
Next: the bookshelf, your own books in a schema of your own, the database a web app reads later.
