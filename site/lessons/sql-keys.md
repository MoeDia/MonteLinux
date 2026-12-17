---
id: sql-keys
title: Keys and the rules a table keeps
part: programming
order: 410
minutes: 25
needs: [sql-tables-types]
---
## idea
A rule on a column is a constraint. The table checks it on every change and refuses the change that breaks it, with an ERROR that names the rule.

```term PRIMARY KEY
the column that names each row: never NULL, never twice
```
```term REFERENCES
a foreign key: the value must be a key in the other table
```

NOT NULL refuses a missing value. UNIQUE refuses a value the column already has. `CHECK (year > 0)` refuses a row where the test is false. A NULL year is unknown, not false, so it passes.

Why two tables? With the author's name in every book's row, one fact is kept many times. Misspell it once, and there are two Sosekis. Here the name is written once, in authors; each book carries only the author's number. One UPDATE corrects it for every book. That is normalisation.

```term normalisation
designing tables so each fact is written once; other tables point to it by its key
```

Two questions find the repeats. Does a cell hold two values? Give each its own row. Does a column tell about something other than its row's key? A publisher's city is about the publisher, not the book: it goes in a table of publishers.

A foreign key works both ways. A book cannot point at an author who is not there, and an author cannot be deleted while a book still points at them. psql runs the rest of a file after an ERROR; the refused statement simply did nothing, so read every ERROR line.

## example
Two tables: authors, and books that point at their author by number. Save this as `~/code/sql/authors.sql`:

```sql
DROP TABLE IF EXISTS books, authors;
CREATE TABLE authors (
  id   int PRIMARY KEY,
  name text NOT NULL UNIQUE
);
CREATE TABLE books (
  id        int PRIMARY KEY,
  title     text NOT NULL,
  year      int CHECK (year > 0),
  author_id int REFERENCES authors (id)
);
INSERT INTO authors VALUES (1, 'Natsume Soseki'), (2, 'Osamu Dazai');
INSERT INTO books VALUES
  (1, 'Kokoro', 1914, 1),
  (2, 'Botchan', 1906, 1),
  (3, 'No Longer Human', 1948, 2);
SELECT * FROM books;
```
```bash
cd ~/code/sql
psql -q -f authors.sql
```
```output
 id |      title      | year | author_id
----+-----------------+------+-----------
  1 | Kokoro          | 1914 |         1
  2 | Botchan         | 1906 |         1
  3 | No Longer Human | 1948 |         2
(3 rows)
```

## exercise
Copy `authors.sql` to `keys.sql` (`cp authors.sql keys.sql`) and open it in nvim. Before the SELECT, insert a fourth book whose author does not exist: `(4, 'Ghost', 1950, 9)`. Change the last line to `SELECT count(*) FROM books;` (count(*) counts the rows). Predict the count, then run `psql -q -f keys.sql`. Read the ERROR: which rule refused Ghost?

Then add `DELETE FROM authors WHERE id = 1;` before the count and run it again. Is Soseki gone?

```hint
Look at the line in the ERROR that says what the insert violates.
```

```answer
The new lines in keys.sql:

INSERT INTO books VALUES (4, 'Ghost', 1950, 9);
SELECT count(*) FROM books;

psql prints an ERROR: the insert violates a foreign key constraint on books, and a DETAIL saying key (author_id)=(9) is not present in table "authors". The count is 3: the refused row never went in.

The DELETE is refused too, with an ERROR that the key is still referenced from table "books". Soseki stays, because two books point at him.
```

## quiz
```quiz
q: Which constraint names each row, never empty and never twice?
a: PRIMARY KEY
```
```quiz
q: Which word makes a column point at a key in another table?
a: REFERENCES
```
```quiz
q: A table holds title, author and the author's birth year. Which two tables would you make instead?
a: authors (id, name, born) and books (id, title, author_id), with author_id REFERENCES authors (id)
```

## mistakes
- `DROP TABLE authors` while books points at it: refused. Drop books first, or both in one DROP: `DROP TABLE books, authors;`.
- REFERENCES to a column that is not a key: refused. It needs a PRIMARY KEY or UNIQUE column.
- No NOT NULL on the foreign key: a book with no author is allowed, because NULL points nowhere and breaks no rule. Add NOT NULL when every book must have one.
- Two authors in one cell, 'Soseki, Dazai': `=` finds neither. One value per cell; use another table for the pairs.

## next
Next: a small project that puts keys, WHERE, ORDER BY and LIMIT to work: who has my book.
