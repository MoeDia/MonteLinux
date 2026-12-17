---
id: sql-tables-types
title: Tables with types; rows that change
part: programming
order: 400
minutes: 20
needs: [sql-order-limit]
---
## idea
CREATE TABLE gives every column a name and a type. The type decides what the column accepts and how it sorts. DEFAULT is the value a column takes when an INSERT leaves it out.

```term column type
text words, int whole numbers, numeric exact decimals, boolean true or false, date one day
```
```term UPDATE / DELETE
UPDATE table SET column = value WHERE condition · DELETE FROM table WHERE condition
```

A type is a promise the database keeps for you. It checks every value on its way in. 'soon' is not a date, so it is refused. 2.5 pages is quietly rounded to 3, because int holds only whole numbers. Sums that must be exact, like money, take numeric; real and double precision are approximate.

INSERT can name its columns. The values fill those columns in that order; the rest take their DEFAULT, or NULL when there is none. UPDATE and DELETE take a WHERE, the same one SELECT uses. Write the WHERE as a SELECT first and look at the rows it finds. Then use that same WHERE in your UPDATE or DELETE.

`'2026-11-01'::date` turns the text into a date: `::` names the type you want. Adding a whole number to a date adds days.

## example
A reading list: a table with four types, two rows, one finished, one given up. Save this as `~/code/sql/list.sql`:

```sql
DROP TABLE IF EXISTS reading;
CREATE TABLE reading (
  title    text,
  pages    int,
  started  date,
  finished boolean DEFAULT false
);
INSERT INTO reading (title, pages, started) VALUES
  ('Kokoro', 248, '2026-11-01'),
  ('Botchan', 176, '2026-11-05');
UPDATE reading SET finished = true WHERE title = 'Kokoro';
DELETE FROM reading WHERE title = 'Botchan';
SELECT * FROM reading;
```
```bash
cd ~/code/sql
psql -q -f list.sql
```
```output
 title  | pages |  started   | finished
--------+-------+------------+----------
 Kokoro |   248 | 2026-11-01 | t
(1 row)
```

psql shows true as `t` and false as `f`.

## exercise
In `~/code/sql`, make `reading.sql`. Start with the example's DROP and CREATE TABLE. Insert three books: Kokoro, 248 pages, started 2026-11-01; Botchan, 176 pages, started 2026-11-05; Rashomon, 32 pages, started 2026-11-07. Mark Rashomon finished with an UPDATE. Last, `SELECT title, finished FROM reading ORDER BY title;`. Run it with `psql -q -f reading.sql`.

Then predict, and try: add `UPDATE reading SET pages = pages + 10;` with no WHERE, and run the file without `-q`. What does psql say about that UPDATE?

```hint
INSERT INTO reading (title, pages, started) VALUES, then each row in brackets, a comma between rows and a semicolon after the last.
```

```answer
reading.sql:

DROP TABLE IF EXISTS reading;
CREATE TABLE reading (
  title    text,
  pages    int,
  started  date,
  finished boolean DEFAULT false
);
INSERT INTO reading (title, pages, started) VALUES
  ('Kokoro', 248, '2026-11-01'),
  ('Botchan', 176, '2026-11-05'),
  ('Rashomon', 32, '2026-11-07');
UPDATE reading SET finished = true WHERE title = 'Rashomon';
SELECT title, finished FROM reading ORDER BY title;

The answer: Botchan f, Kokoro f, Rashomon t. The two not named in the UPDATE kept their DEFAULT, false.

With no WHERE, psql says UPDATE 3: every row changed. Take that line out again.
```

## quiz
```quiz
q: Which statement changes values in rows that are already there?
a: UPDATE
```
```quiz
q: Which word gives a column its value when an INSERT leaves it out?
a: DEFAULT
```
```quiz
q: What does SELECT '2026-11-01'::date + 30; answer?
a: 2026-12-01
```

## mistakes
- UPDATE or DELETE with no WHERE: every row changes, or every row is gone, and psql does not ask first. Run the WHERE as a SELECT first.
- Values in the wrong order: INSERT fills the columns in the order you name them, or the table's own order when you name none. Name the columns.
- A date written 01/11/2026: PostgreSQL here reads it as 11 January. Write '2026-11-01', year first.

## next
Next: keys, and the rules a table enforces: NOT NULL, UNIQUE and CHECK.
