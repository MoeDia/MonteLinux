---
id: proj-minutes
title: "Project: minutes by author"
part: programming
order: 950
minutes: 25
needs: [sql-bookshelf]
---
## idea
Nothing new here. You build one small reading log from what you know: tables and keys, a `CHECK`, transactions, `GROUP BY` and `HAVING`. Each sitting is a book and its minutes. Each day goes in whole, or not at all.

```term sitting
one time you sat down with one book, and how many minutes it lasted
```

Build it in four pieces, and run the file after each one:

1. The tables: `books`, and `sittings` that point at a book.
2. The rule: a sitting has more than zero minutes.
3. The days: three days, each its own transaction. One day holds a mistake.
4. The question: minutes by author, largest first, only the authors read for 30 minutes or more.

The question runs in a fixed order. `FROM` and `JOIN` make the pairs of book and sitting first. `GROUP BY` gathers the pairs of each author. `HAVING` drops the small groups, and `ORDER BY` sorts what is left.

The transactions protect the days. A day with a mistake leaves no half day behind it: when one statement inside `BEGIN` fails, PostgreSQL refuses the rest, and the `COMMIT` becomes a `ROLLBACK`.

## example
Two tables, one day's reading put in as one transaction, and the minutes added up by author:

```sql
CREATE TABLE books (id int PRIMARY KEY, author text NOT NULL);
CREATE TABLE sittings (book_id int REFERENCES books (id), minutes int);
BEGIN;
INSERT INTO books VALUES (1, 'Natsume Soseki'), (2, 'Murasaki Shikibu');
INSERT INTO sittings VALUES (1, 40), (1, 35), (2, 25);
COMMIT;
SELECT b.author, sum(s.minutes) AS minutes
FROM books b JOIN sittings s ON s.book_id = b.id
GROUP BY b.author
ORDER BY minutes DESC;
```
```output
      author      | minutes
------------------+---------
 Natsume Soseki   |      75
 Murasaki Shikibu |      25
(2 rows)
```

## exercise
Build `minutes.sql` in the four pieces. Predict first: on the second day you read Botchan for 30 minutes, then typed 0 minutes for The Tale of Genji. Do the 30 minutes count?

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter, then `nvim minutes.sql` and Enter, then `i`.

1. and 2. Start with `DROP TABLE IF EXISTS sittings, books;` then copy the example's tables. Give `books` a `title text NOT NULL` column after `id`. Give `sittings` a `day date NOT NULL` column before `minutes`. Make it `minutes int NOT NULL CHECK (minutes > 0)`.
3. Insert four books: 1 Kokoro and 2 Botchan by Natsume Soseki, 3 The Tale of Genji by Murasaki Shikibu, 4 Rashomon by Ryunosuke Akutagawa. Day one, 2026-12-01: Kokoro 40, The Tale of Genji 25. Day two, 2026-12-02: Botchan 30, then The Tale of Genji 0, as two `INSERT`s. Day three, 2026-12-03: Botchan 35, The Tale of Genji 20, Rashomon 15. Put each day between `BEGIN;` and `COMMIT;`.
4. Write the example's `SELECT`, and add `HAVING sum(s.minutes) >= 30` after `GROUP BY`.

Press Esc, type `:wq` and press Enter. Run `psql -X -q -f minutes.sql`. Read the ERROR, then the two rows. Akutagawa read for 15 minutes and is not in the answer: which clause dropped him?

```hint
After an error inside BEGIN, the rest of that day is refused, and its COMMIT becomes a ROLLBACK.
```

```answer
minutes.sql:

DROP TABLE IF EXISTS sittings, books;
CREATE TABLE books (id int PRIMARY KEY, title text NOT NULL, author text NOT NULL);
CREATE TABLE sittings (
  book_id int NOT NULL REFERENCES books (id),
  day date NOT NULL,
  minutes int NOT NULL CHECK (minutes > 0)
);
INSERT INTO books VALUES
  (1, 'Kokoro', 'Natsume Soseki'), (2, 'Botchan', 'Natsume Soseki'),
  (3, 'The Tale of Genji', 'Murasaki Shikibu'), (4, 'Rashomon', 'Ryunosuke Akutagawa');
BEGIN;
INSERT INTO sittings VALUES (1, '2026-12-01', 40), (3, '2026-12-01', 25);
COMMIT;
BEGIN;
INSERT INTO sittings VALUES (2, '2026-12-02', 30);
INSERT INTO sittings VALUES (3, '2026-12-02', 0);
COMMIT;
BEGIN;
INSERT INTO sittings VALUES (2, '2026-12-03', 35), (3, '2026-12-03', 20), (4, '2026-12-03', 15);
COMMIT;
SELECT b.author, sum(s.minutes)
FROM books b JOIN sittings s ON s.book_id = b.id
GROUP BY b.author
HAVING sum(s.minutes) >= 30
ORDER BY sum(s.minutes) DESC;

The CHECK refuses the 0, so day two is rolled back whole: the 30 minutes of Botchan are lost with it. The answer is Natsume Soseki 75 and Murasaki Shikibu 45.

HAVING dropped Akutagawa. With HAVING sum(s.minutes) >= 10 he comes back with 15.
```

## quiz
```quiz
q: What happens to a whole transaction when one of its statements fails?
a: It is rolled back: none of its changes are kept.
```
```quiz
q: Which clause drops the groups with too few minutes?
a: HAVING
```
```quiz
q: Which clause makes one answer row for each author?
a: GROUP BY
```

## mistakes
- Putting the 0 in a transaction of its own: then Botchan's 30 minutes stay, and day two is half kept. Keep each whole day between one `BEGIN` and one `COMMIT`.
- Writing `HAVING` before `GROUP BY`: a syntax error. The order is `GROUP BY`, `HAVING`, `ORDER BY`.
- Writing `WHERE sum(s.minutes) >= 30`: `WHERE` sees single rows, never a group's sum, so PostgreSQL refuses it. Use `HAVING`.

## next
Next: the web, starting with a page of plain HTML; later lessons show your shelf on it.
