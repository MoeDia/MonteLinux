---
id: sql-joins
title: JOIN puts two tables side by side
part: programming
order: 430
minutes: 20
needs: [sql-keys]
---
## idea
JOIN pairs each row of one table with the rows of the other where ON is true. Here each book finds the author whose id is its author_id. A short name after a table, `books b`, lets you write `b.title`: the column title of books. When both tables have an id, the short name says which one you mean.

```term JOIN ON
FROM a JOIN b ON condition: the pairs of rows where the condition is true
```
```term LEFT JOIN
every row of the left table, with NULLs where the right has no match
```

Think of a JOIN as every pair of rows: a row of authors next to a row of books. ON keeps only the true pairs. Three authors and three books make nine pairs; ON keeps three. The database usually finds the matches a quicker way, without trying every pair. CROSS JOIN, with no ON, really does give all nine. It is almost never what you meant.

Below, Yukio Mishima has no book, so a plain JOIN leaves him out: it keeps only rows that found a partner. LEFT JOIN keeps every row of the table written first, and fills the other table's columns with NULL where nothing matched. psql shows NULL as an empty cell.

## example
Each book next to its author's name, read from two tables at once. Save this as `~/code/sql/join.sql`:

```sql
DROP TABLE IF EXISTS books, authors;
CREATE TABLE authors (id int PRIMARY KEY, name text NOT NULL);
CREATE TABLE books (
  id int PRIMARY KEY, title text NOT NULL, author_id int REFERENCES authors (id)
);
INSERT INTO authors VALUES (1, 'Natsume Soseki'), (2, 'Osamu Dazai'), (3, 'Yukio Mishima');
INSERT INTO books VALUES (1, 'Kokoro', 1), (2, 'Botchan', 1), (3, 'No Longer Human', 2);
SELECT b.title, a.name
FROM books b JOIN authors a ON a.id = b.author_id
ORDER BY b.title;
```
```bash
cd ~/code/sql
psql -q -f join.sql
```
```output
      title      |      name
-----------------+----------------
 Botchan         | Natsume Soseki
 Kokoro          | Natsume Soseki
 No Longer Human | Osamu Dazai
(3 rows)
```

## exercise
In `~/code/sql`, make `pairs.sql`. Start with the example's DROP, tables and INSERTs. Last, list every author's name with the titles of their books, the authors with no book too, sorted by name, then title. Run it with `psql -q -f pairs.sql`.

Then predict, and try: swap the two tables, `FROM books b LEFT JOIN authors a`. Does Mishima still appear?

```hint
Every author must stay, so authors is the table written first, and the join is a LEFT JOIN.
```

```answer
The last lines of pairs.sql:

SELECT a.name, b.title
FROM authors a LEFT JOIN books b ON b.author_id = a.id
ORDER BY a.name, b.title;

The answer has four rows: Natsume Soseki with Botchan, Natsume Soseki with Kokoro, Osamu Dazai with No Longer Human, and Yukio Mishima with an empty title.

Swapped, Mishima is gone: books is now the left table, and no book points at him.
```

## quiz
```quiz
q: Which word, after JOIN, gives the condition a pair must meet?
a: ON
```
```quiz
q: Which join keeps every row of the first table, matched or not?
a: LEFT JOIN
```
```quiz
q: Three authors, three books, CROSS JOIN. How many rows?
a: nine: every row meets every row
```

## mistakes
- A plain JOIN where some rows have no partner: those rows quietly vanish. Use LEFT JOIN, with the table that must stay written first.
- `id` with no table name when both tables have an id: psql says column reference "id" is ambiguous. Write `a.id` or `b.id`.
- ON joining the wrong columns, `a.id = b.id`: it pairs author 1 with book 1, which means nothing, and no error warns you. Join the foreign key to the key it points at.

## next
Next: count, sum and avg, and GROUP BY: one answer for each author.
