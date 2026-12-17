---
id: sql-where
title: WHERE keeps the rows that match
part: programming
order: 830
minutes: 20
needs: [sql-first-select]
---
## idea
WHERE comes after FROM and holds a condition. The database tests it on every row and keeps only the rows where it is true. A row where it is false stays out of the answer.

```term WHERE
WHERE condition: keep only the rows where the condition is true
```
```term AND / OR
AND: both conditions true; OR: at least one; NOT turns a condition around
```

Comparisons are `=` for equal, `<>` for not equal (PostgreSQL also takes `!=`), and `<` `>` `<=` `>=`. One `=` sign, not two. Text is compared exactly, capitals too: 'Kokoro' and 'kokoro' are different. `BETWEEN 1900 AND 1920` is a short way to write `year >= 1900 AND year <= 1920`; both ends count.

A missing value in SQL is NULL: not zero, not empty, but unknown. Any comparison with NULL is unknown too, so `WHERE year = NULL` keeps no row at all, not even the rows with no year. To find them, write `WHERE year IS NULL`, and `IS NOT NULL` for the rest.

```term NULL
SQL's mark for a missing value: unknown, not zero and not empty text
```

## example
Five books, and one question: which were written before 1920? Save this as `~/code/sql/before.sql`:

```sql
DROP TABLE IF EXISTS books;
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('The Book of Five Rings', 'Miyamoto Musashi', 1645),
  ('Kokoro', 'Natsume Soseki', 1914),
  ('Botchan', 'Natsume Soseki', 1906),
  ('Rashomon', 'Ryunosuke Akutagawa', 1915);
SELECT title, year FROM books WHERE year < 1920;
```

Run it. If psql cannot connect, start the server first with `sudo sv up postgresql18`.

```bash
cd ~/code/sql
psql -q -f before.sql
```
```output
         title          | year
------------------------+------
 The Book of Five Rings | 1645
 Kokoro                 | 1914
 Botchan                | 1906
 Rashomon               | 1915
(4 rows)
```

No Longer Human, from 1948, fails the test and stays out.

## exercise
In `~/code/sql`, make `soseki.sql`. Start with the example's DROP, CREATE TABLE and INSERT lines. Last, write a SELECT for the titles by Natsume Soseki written after 1910. Run it with `psql -q -f soseki.sql`: one row comes back.

Then predict, and try: change AND to OR and run it again. Which books come back now, and why is No Longer Human one of them?

```hint
One condition on each side of AND. The name goes in single quotes.
```

```answer
The last line of soseki.sql:

SELECT title FROM books WHERE author = 'Natsume Soseki' AND year > 1910;

It prints one row: Kokoro. Botchan is by Soseki but from 1906.

With OR, four books come back: Kokoro, Botchan, No Longer Human and Rashomon. No Longer Human is from 1948, so its second condition is true, and with OR one true condition is enough. Only The Book of Five Rings fails both.
```

## quiz
```quiz
q: Which word keeps only the rows that match a condition?
a: WHERE
```
```quiz
q: Which two signs does standard SQL use for "not equal"?
a: <>
```
```quiz
q: Which words find the rows with no value in a column?
a: IS NULL
```

## mistakes
- Two equal signs: `==` is not SQL, and psql answers with an error. One `=` compares.
- Text without quotes: `WHERE author = Soseki` looks for a column called soseki and fails. Put text in single quotes.
- `year = NULL`: it keeps nothing, with no error. Write `year IS NULL`.

## next
Next: ORDER BY puts the rows in order, and LIMIT keeps the first few.
