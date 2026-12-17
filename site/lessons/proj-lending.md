---
id: proj-lending
title: Project: who has my book
part: programming
order: 420
minutes: 25
needs: [sql-keys]
---
## idea
Nothing new here. You build one small database from the last few lessons. It remembers which of your books a friend has. Each fact is written once, and the rules refuse a loan that makes no sense.

Build it in four pieces, and run the file after each one:

- The tables: friends and loans, each with a primary key.
- The rules: a loan needs a title, a date and a friend who exists.
- The rows: two friends, three loans, and one loan to a friend who is not there.
- The question: what one friend has, newest loan first, only the first two.

Four habits make a small database you can trust. Keys name each row. NOT NULL leaves no hole. REFERENCES refuses a loan to nobody. WHERE, ORDER BY and LIMIT turn the table into an answer: keep the true rows, sort them, cut the list.

Running the file after each piece means an ERROR points at the piece you just wrote, not at four pieces at once. Because the file starts by dropping its tables, you can run it as often as you like.

## example
The start of it: a loan points at a friend, and the table refuses a loan to nobody. Save this as `~/code/sql/start.sql`:

```sql
DROP TABLE IF EXISTS loans, friends;
CREATE TABLE friends (id int PRIMARY KEY, name text NOT NULL);
CREATE TABLE loans (
  id int PRIMARY KEY,
  title text NOT NULL,
  friend_id int NOT NULL REFERENCES friends (id)
);
INSERT INTO friends VALUES (1, 'Aiko');
INSERT INTO loans VALUES (1, 'Kokoro', 1);
SELECT title FROM loans;
```
```bash
cd ~/code/sql
psql -q -f start.sql
```
```output
 title
--------
 Kokoro
(1 row)
```

## exercise
Before you start, predict: a loan names friend 9, and no friend 9 exists. Is the loan stored?

In `~/code/sql`, make `lending.sql`.

- Pieces 1 and 2: start with the example's DROP and two CREATE TABLEs. Add a column `lent date NOT NULL` to loans, after title.
- Piece 3: insert friends 1 Aiko and 2 Ren. Insert four loans: loan 1 is Kokoro to friend 1 on 2026-11-02; loan 2 is Botchan to 2 on 2026-11-20; loan 3 is No Longer Human to 1 on 2026-12-01; loan 4 is Ghost to 9 on 2026-12-02.
- Piece 4: `SELECT title, lent FROM loans WHERE friend_id = 1 ORDER BY lent DESC LIMIT 2;`

Run it with `psql -q -f lending.sql`. Read the ERROR, then the two rows. Last, say in one sentence why Aiko's name is in friends only, and not in every loan.

```hint
Dates go in single quotes: '2026-12-01'. Put the loan to friend 9 in an INSERT of its own, so its ERROR does not take the other three loans with it.
```

```answer
lending.sql:

DROP TABLE IF EXISTS loans, friends;
CREATE TABLE friends (id int PRIMARY KEY, name text NOT NULL);
CREATE TABLE loans (
  id int PRIMARY KEY,
  title text NOT NULL,
  lent date NOT NULL,
  friend_id int NOT NULL REFERENCES friends (id)
);
INSERT INTO friends VALUES (1, 'Aiko'), (2, 'Ren');
INSERT INTO loans VALUES
  (1, 'Kokoro', '2026-11-02', 1),
  (2, 'Botchan', '2026-11-20', 2),
  (3, 'No Longer Human', '2026-12-01', 1);
INSERT INTO loans VALUES (4, 'Ghost', '2026-12-02', 9);
SELECT title, lent FROM loans WHERE friend_id = 1 ORDER BY lent DESC LIMIT 2;

The foreign key refuses Ghost with an ERROR: key (friend_id)=(9) is not present in table "friends". Then the answer:

      title      |    lent
-----------------+------------
 No Longer Human | 2026-12-01
 Kokoro          | 2026-11-02
(2 rows)

Aiko's name is written once, so a spelling fix is one change to one row, and no loan can disagree with another about her name.
```

## quiz
```quiz
q: What refuses a loan to a friend who is not there?
a: the foreign key: REFERENCES friends (id)
```
```quiz
q: Which word sorts the newest loan first?
a: DESC
```
```quiz
q: All four loans are in one INSERT, and one names friend 9. How many loans are stored?
a: none: one INSERT is all or nothing, so the whole statement is refused
```

## mistakes
- Dropping friends before loans: refused, because loans still points at it. Drop loans first, or both in one statement.
- A date without quotes: 2026-12-01 is read as a sum, 2013, and the INSERT fails because an integer is not a date. Write '2026-12-01'.
- ORDER BY before WHERE: a syntax error. The order is WHERE, ORDER BY, LIMIT.

## next
Next: JOIN puts a loan and its friend's name side by side again.
