---
id: sql-bookshelf
title: "The bookshelf: your books, your schema"
part: programming
order: 490
minutes: 25
needs: [sql-psycopg]
---
## idea
A schema is a named folder of tables inside one database. `shelf.books` is the table `books` in the schema `shelf`, so it never meets the `books` of the earlier lessons, which live in the schema `public`. The bookshelf is yours from now on: the web app of later lessons reads its three tables, `authors`, `books` and `reads`.

```term CREATE SCHEMA
CREATE SCHEMA shelf: a folder of tables; its tables are written shelf.NAME.
```
```term GENERATED ALWAYS AS IDENTITY
a column PostgreSQL numbers by itself: 1, 2, 3, for each new row
```

An identity column gives each new row the next number, so an `INSERT` leaves the id out. `RETURNING id` shows the numbers it gave. The numbers only go up; one taken by a failed `INSERT` is not used again.

A row of `reads` is one book on one day: the page you reached. The key is the two columns together, so one book has one row a day. A book's progress is the highest page reached, as a share of its pages. `max(r.page) * 100 / b.pages` divides whole numbers, so the answer is a whole number too: 7 * 100 / 9 is 77, not 77.8.

`DROP SCHEMA shelf CASCADE` drops the schema and every table in it. So `bookshelf.sql` is the file to start again from, not one to run each day. A day's reading goes in with one `INSERT`, and `pg_dump -n shelf` keeps a copy of the whole shelf.

## example
A shelf of books and the pages read each day; the query says how far each book is:

```sql
CREATE SCHEMA shelf;
CREATE TABLE shelf.books (
  id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  title text NOT NULL,
  pages int NOT NULL CHECK (pages > 0)
);
CREATE TABLE shelf.reads (
  book_id int NOT NULL REFERENCES shelf.books (id),
  day date NOT NULL DEFAULT current_date,
  page int NOT NULL CHECK (page > 0),
  PRIMARY KEY (book_id, day)
);
INSERT INTO shelf.books (title, pages) VALUES ('Kokoro', 248), ('The Tale of Genji', 970) RETURNING id, title;
INSERT INTO shelf.reads VALUES (1, '2026-11-01', 40), (1, '2026-11-02', 124), (2, '2026-11-02', 97);
SELECT b.title, max(r.page) * 100 / b.pages AS percent
FROM shelf.books b JOIN shelf.reads r ON r.book_id = b.id
GROUP BY b.title, b.pages ORDER BY b.title;
```
```output
 id |       title
----+-------------------
  1 | Kokoro
  2 | The Tale of Genji
(2 rows)

       title       | percent
-------------------+---------
 Kokoro            |      50
 The Tale of Genji |      10
(2 rows)
```

## exercise
Build the shelf in `bookshelf.sql`, then print each book's progress from Python in `progress.py`.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter.

1. `nvim bookshelf.sql`. Start with `DROP SCHEMA IF EXISTS shelf CASCADE;` and `CREATE SCHEMA shelf;`. Make `shelf.authors`: an identity `id`, a `name` that is `NOT NULL` and `UNIQUE`. Make `shelf.books`: an identity `id`, a `title`, an `author_id` that `REFERENCES shelf.authors`, `pages` over 0. Add the example's `shelf.reads`.
2. The data. Authors, in this order: Natsume Soseki, Murasaki Shikibu, Yukio Mishima. Their books: Kokoro, 248 pages; The Tale of Genji, 970; The Sound of Waves, 175. Reads: Kokoro page 40 on 2026-11-01 and 124 on 2026-11-02; The Tale of Genji 97 on 2026-11-02. Save, then run `psql -f bookshelf.sql`.
3. `nvim progress.py`. A string in three quotes, `"""` to `"""`, may span lines: put the query in one. Ask for each book's title, author and percent, by title, with a `LEFT JOIN` to `shelf.reads` so The Sound of Waves stays. Print lines like `Kokoro, Natsume Soseki: 50 %`, or `not started` when the percent is `None`. Run it with `uv run --with "psycopg[binary]" progress.py`.

```hint
The authors get the ids 1, 2 and 3 in the order they go in. A book with no reads has max(r.page) NULL, and psycopg gives NULL to Python as None.
```

```answer
bookshelf.sql:

DROP SCHEMA IF EXISTS shelf CASCADE;
CREATE SCHEMA shelf;
CREATE TABLE shelf.authors (
  id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name text NOT NULL UNIQUE
);
CREATE TABLE shelf.books (
  id int GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  title text NOT NULL,
  author_id int NOT NULL REFERENCES shelf.authors (id),
  pages int NOT NULL CHECK (pages > 0)
);
CREATE TABLE shelf.reads (
  book_id int NOT NULL REFERENCES shelf.books (id),
  day date NOT NULL DEFAULT current_date,
  page int NOT NULL CHECK (page > 0),
  PRIMARY KEY (book_id, day)
);
INSERT INTO shelf.authors (name) VALUES ('Natsume Soseki'), ('Murasaki Shikibu'), ('Yukio Mishima');
INSERT INTO shelf.books (title, author_id, pages) VALUES ('Kokoro', 1, 248), ('The Tale of Genji', 2, 970), ('The Sound of Waves', 3, 175);
INSERT INTO shelf.reads VALUES (1, '2026-11-01', 40), (1, '2026-11-02', 124), (2, '2026-11-02', 97);

progress.py:

import psycopg

query = """
SELECT b.title, a.name, max(r.page) * 100 / b.pages
FROM shelf.books b
JOIN shelf.authors a ON a.id = b.author_id
LEFT JOIN shelf.reads r ON r.book_id = b.id
GROUP BY b.title, a.name, b.pages
ORDER BY b.title
"""

with psycopg.connect("host=/tmp") as conn:
    for title, author, percent in conn.execute(query):
        if percent is None:
            print(f"{title}, {author}: not started")
        else:
            print(f"{title}, {author}: {percent} %")

It prints:
Kokoro, Natsume Soseki: 50 %
The Sound of Waves, Yukio Mishima: not started
The Tale of Genji, Murasaki Shikibu: 10 %
```

## quiz
```quiz
q: Which statement makes a folder of tables?
a: CREATE SCHEMA
```
```quiz
q: Which word makes an INSERT give back the ids it made?
a: RETURNING
```
```quiz
q: What does psycopg give Python for a NULL?
a: None
```
```quiz
q: What is 7 * 100 / 9 in PostgreSQL, with whole numbers?
a: 77; the part after the point is dropped.
```

## mistakes
- Putting an id into the `INSERT`: PostgreSQL says cannot insert a non-DEFAULT value into column "id". Leave `id` out of the column list; the identity numbers itself.
- Writing `books` instead of `shelf.books`: you get the earlier lessons' table from the schema `public`. Always write the schema name.
- Joining `shelf.reads` with a plain `JOIN`: a book with no reads drops out of the list. Use `LEFT JOIN` to keep it.
- Adding a second read for the same book and day: duplicate key value violates unique constraint "reads_pkey". Change that day's row with `UPDATE` instead.

## next
Next: the web, starting with a page of plain HTML; later lessons show this shelf on it.
