---
id: sql-order-limit
title: ORDER BY sorts, LIMIT keeps the first few
part: programming
order: 840
minutes: 20
needs: [sql-where]
---
## idea
A table has no order of its own. Without ORDER BY the database hands rows back in whatever order is quickest, and that order can change. ORDER BY says which column decides. ASC, the default, is smallest first; DESC is largest first.

```term ORDER BY
ORDER BY column [ASC | DESC]: sort the answer by that column
```
```term LIMIT
LIMIT n: keep only the first n rows of the answer
```

Text sorts by the language rules the database was made with. On this PC that is en_US.UTF-8, where capitals and small letters sort together: 'apple' comes before 'Zebra'. In psql, `\l` lists your databases, and its Collate column shows the rules each one uses.

The parts are always written in this order: SELECT, FROM, WHERE, ORDER BY, LIMIT. `ORDER BY author, year` sorts by author, and by year among books by the same author. `OFFSET 3` skips the first three rows: `LIMIT 3 OFFSET 3` is the second page of three.

The database runs the parts in a different order from the one you write. It reads FROM, then WHERE, then SELECT, then ORDER BY, and LIMIT last. So LIMIT always cuts the sorted answer, never the table. NULL counts as larger than any value: last with ASC, first with DESC.

## example
The same five books, newest first, and only the top three. Save this as `~/code/sql/newest.sql`:

```sql
DROP TABLE IF EXISTS books;
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('The Book of Five Rings', 'Miyamoto Musashi', 1645),
  ('Kokoro', 'Natsume Soseki', 1914),
  ('Botchan', 'Natsume Soseki', 1906),
  ('Rashomon', 'Ryunosuke Akutagawa', 1915);
SELECT title, year FROM books ORDER BY year DESC LIMIT 3;
```
```bash
cd ~/code/sql
psql -q -f newest.sql
```
```output
      title      | year
-----------------+------
 No Longer Human | 1948
 Rashomon        | 1915
 Kokoro          | 1914
(3 rows)
```

## exercise
In `~/code/sql`, make `oldest.sql`. Start with the example's DROP, CREATE TABLE and INSERT lines. Last, write a SELECT for the titles of the two oldest books, the oldest first. Run it with `psql -q -f oldest.sql`.

Then predict, and try: take LIMIT 2 out, and sort by author, then by year. Where do Soseki's two books land, and which of them comes first?

```hint
Oldest first is the smallest year first: ASC, which ORDER BY does when you say nothing. ORDER BY comes before LIMIT.
```

```answer
The last line of oldest.sql:

SELECT title FROM books ORDER BY year LIMIT 2;

It prints The Book of Five Rings, then Botchan.

With ORDER BY author, year and no LIMIT, the titles come in this order: The Book of Five Rings, Botchan, Kokoro, No Longer Human, Rashomon. Miyamoto comes first by letter, Natsume second; among Soseki's two books, Botchan (1906) comes before Kokoro (1914).
```

## quiz
```quiz
q: Which word sorts from largest to smallest?
a: DESC
```
```quiz
q: Which word keeps only the first few rows?
a: LIMIT
```
```quiz
q: Which word skips rows before LIMIT counts?
a: OFFSET
```

## mistakes
- LIMIT with no ORDER BY: some rows come back, but which ones is up to the database. Always sort before you cut.
- LIMIT written before ORDER BY: psql answers with a syntax error. ORDER BY comes first.
- DESC on the wrong column: `ORDER BY author, year DESC` sorts only the year from largest. Put DESC after each column it should turn around.

## next
Next: making tables with types of your own, and changing rows with INSERT, UPDATE and DELETE.
