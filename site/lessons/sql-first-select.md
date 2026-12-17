---
id: sql-first-select
title: A table, and the question you ask it
part: programming
order: 370
minutes: 25
needs: [reading-docs]
---
## idea
A database keeps data in tables. A table has named columns, and each row holds one thing: here, one book. SQL is the language you use to ask the database. Its answer is a table too.

```term database
a named set of tables that PostgreSQL keeps on disk
```
```term SQL
the language you ask a database in: SELECT title FROM books;
```
```term table
rows and named columns; every row has the same columns
```
```term SELECT
SELECT columns FROM table: read those columns of every row
```

SELECT names the columns you want, FROM names the table. SELECT * means every column. A semicolon ends each statement. SQL's own words are not case-sensitive, but writing them in capitals keeps them apart from your names. Text goes in single quotes: 'Kokoro'.

The database on this PC is PostgreSQL. It is a server: a program that runs in the background as a runit service, `postgresql18`. It is off until you start it once, below.

```term psql
the terminal program that sends your SQL to the PostgreSQL server and shows the answer
```

Every column has a type. text holds words and int holds whole numbers, so a year written as a word, 'nineteen', is refused.

## example
First, the one-time setup. Press Super+Enter: a terminal opens. Type each line and press Enter.

```bash
sudo ln -s /etc/sv/postgresql18 /var/service/
sudo sv status postgresql18
sudo -u postgres createuser --superuser "$USER"
createdb "$USER"
```

- The first line links the service into `/var/service`: runit starts it within a few seconds, and again at every boot. The very first start also creates the database files in `/var/lib/postgresql18`.
- The second shows its state. Wait until it starts with `run:`; if it says `down:`, wait a few seconds and ask again.
- The third makes you a PostgreSQL user with your own login name. Only the `postgres` system user may do that, hence `sudo -u postgres`. A warning that it could not change directory is harmless.
- The fourth makes a database with your name. `psql` with no arguments opens it.

To stop the server starting at boot later, `sudo rm /var/service/postgresql18` removes the link and stops it. The data stays in `/var/lib/postgresql18`, and the `ln -s` line brings it back.

Now three books go into a table, and one question asks for two of its columns. Make a folder and open a file:

```bash
mkdir -p ~/code/sql && cd ~/code/sql
nvim first.sql
```

Press i, type this, press Esc, then type `:wq` and press Enter:

```sql
DROP TABLE IF EXISTS books;
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('The Book of Five Rings', 'Miyamoto Musashi', 1645),
  ('Kokoro', 'Natsume Soseki', 1914);
SELECT title, year FROM books;
```

Run it. `-q` keeps psql quiet about each step, so you see only the answer:

```bash
psql -q -f first.sql
```
```output
         title          | year
------------------------+------
 No Longer Human        | 1948
 The Book of Five Rings | 1645
 Kokoro                 | 1914
(3 rows)
```

The very first run also prints a NOTICE that the table does not exist, skipping. That is `DROP TABLE IF EXISTS` saying there was nothing to drop.

## exercise
First, try psql by hand. Type `psql` and press Enter: the prompt becomes your name followed by `=#`. Type `SELECT 6 * 7;` and press Enter. Before you do, predict: what is the column called? Type `\q` and press Enter to leave.

Then, in `~/code/sql`, make `shelf.sql`. Its first line is `DROP TABLE IF EXISTS books;`. Below it, copy the example's CREATE TABLE and INSERT lines. Last, write a SELECT for title and author. Run it with `psql -q -f shelf.sql`.

```hint
A column made by a calculation has no name of its own. Separate the two column names with a comma, and end with a semicolon.
```

```answer
SELECT 6 * 7; answers 42 in a column called ?column?, because a calculation has no name of its own.

shelf.sql:

DROP TABLE IF EXISTS books;
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('The Book of Five Rings', 'Miyamoto Musashi', 1645),
  ('Kokoro', 'Natsume Soseki', 1914);
SELECT title, author FROM books;

Run with psql -q -f shelf.sql: three rows, each title next to its author. Change the last line to SELECT * FROM books; and you get all three columns, title, author, year: the order CREATE TABLE named them in.
```

## quiz
```quiz
q: Which word names the table a SELECT reads from?
a: FROM
```
```quiz
q: Which sign after SELECT means every column?
a: *
```
```quiz
q: Which command shows whether the PostgreSQL server is running?
a: sudo sv status postgresql18
```

## mistakes
- Forgetting the semicolon: psql waits for more, and its prompt changes from `=#` to `-#`. Type `;` and press Enter.
- Double quotes around text: `"Kokoro"` means a column called Kokoro. Text takes single quotes.
- Running psql before the server is up: it says it cannot connect to the server. Check `sudo sv status postgresql18`; if it says `down`, run `sudo sv up postgresql18`.

## next
Next: WHERE, which keeps only the rows that match a question.
