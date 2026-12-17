---
id: sql-group-by
title: count, sum and avg; GROUP BY and HAVING
part: programming
order: 440
minutes: 25
needs: [sql-joins]
---
## idea
An aggregate turns many rows into one value: `count(*)` counts rows, `sum` adds, `avg` is the mean, `min` and `max` find the ends. `GROUP BY author` makes one group for each author and one answer row for each group. `AS` gives an answer column a name you can sort by.

```term GROUP BY
GROUP BY column: one answer row for each different value in that column.
```
```term HAVING
HAVING condition: keeps or drops whole groups, after they are counted.
```

Every column in the `SELECT` must be grouped or inside an aggregate: a group of three Soseki books has no single title. Grouping by a primary key is the one exception, because each group is then one row of that table.

`WHERE` keeps rows before they are grouped; `HAVING` keeps groups after. The parts run in this order, whatever order they are written in: `FROM`, `WHERE`, `GROUP BY`, `HAVING`, `SELECT`, `ORDER BY`, `LIMIT`. So `WHERE` cannot use `count(*)`: when it runs, nothing is counted yet. `ORDER BY` comes after `SELECT`, so it can use a name made with `AS`.

`count(year)` counts only the rows where year is not NULL; `count(*)` counts every row. `avg` also skips NULL: the mean is of the values that are there.

## example
How many books, and the oldest year, for each author:

```sql
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('Kokoro', 'Natsume Soseki', 1914),
  ('Botchan', 'Natsume Soseki', 1906),
  ('I Am a Cat', 'Natsume Soseki', 1905),
  ('Rashomon', 'Ryunosuke Akutagawa', 1915);
SELECT author, count(*) AS n, min(year) AS first
FROM books
GROUP BY author
ORDER BY n DESC, author;
```
```output
       author        | n | first
---------------------+---+-------
 Natsume Soseki      | 3 |  1905
 Osamu Dazai         | 1 |  1948
 Ryunosuke Akutagawa | 1 |  1915
(3 rows)
```

## exercise
List each author with more than one book: the author and how many.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter. Type `nvim prolific.sql` and press Enter, then `i`. Start with `DROP TABLE IF EXISTS books;` so the file can run again, then copy the example's `CREATE TABLE` and `INSERT`. Last, write your `SELECT`. Press Esc, type `:wq` and press Enter. Run it with `psql -f prolific.sql`.

Then predict, and try: add `WHERE year > 1910` before the `GROUP BY`. Does Soseki still have more than one book?

```hint
A condition on a count goes in HAVING, not WHERE.
```

```answer
prolific.sql:

DROP TABLE IF EXISTS books;
CREATE TABLE books (title text, author text, year int);
INSERT INTO books VALUES
  ('No Longer Human', 'Osamu Dazai', 1948),
  ('Kokoro', 'Natsume Soseki', 1914),
  ('Botchan', 'Natsume Soseki', 1906),
  ('I Am a Cat', 'Natsume Soseki', 1905),
  ('Rashomon', 'Ryunosuke Akutagawa', 1915);
SELECT author, count(*) FROM books GROUP BY author HAVING count(*) > 1;

psql shows one row: Natsume Soseki | 3.

With WHERE year > 1910, Soseki keeps only Kokoro, so no group has more than one book: 0 rows.
```

## quiz
```quiz
q: Which clause makes one answer row for each different value?
a: GROUP BY
```
```quiz
q: Which clause keeps or drops whole groups after counting?
a: HAVING
```
```quiz
q: The values 2, 4 and NULL. What is avg of them, and what is count(*)?
a: avg is 3 (NULL is skipped); count(*) is 3 (every row counts).
```

## mistakes
- Writing `WHERE count(*) > 1`: PostgreSQL says aggregate functions are not allowed in WHERE. Put the condition in `HAVING`.
- Selecting `title` while grouping by `author`: the error says title must appear in the GROUP BY clause or be used in an aggregate function. Group by it too, or leave it out.
- Writing `count(column)` when you meant `count(*)`: rows with NULL in that column are not counted. Use `count(*)` to count rows.

## next
Next: an index, and `EXPLAIN`, which shows how the database finds your rows.
