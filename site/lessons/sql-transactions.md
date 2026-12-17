---
id: sql-transactions
title: "BEGIN, COMMIT, ROLLBACK: all or nothing"
part: programming
order: 460
minutes: 25
needs: [sql-indexes-explain]
---
## idea
A transaction is a group of statements that happens all at once or not at all. `BEGIN` starts one. `COMMIT` keeps every change in it; `ROLLBACK` throws them all away, as if none had run. Until `COMMIT`, the changes are seen only inside the transaction: another psql window still sees the old rows.

```term transaction
a group of statements that happens all at once or not at all
```
```term COMMIT
COMMIT: keep every change since BEGIN, for everyone to see.
```
```term ROLLBACK
ROLLBACK: forget every change since BEGIN.
```

Without `BEGIN`, each statement is a transaction of its own and is kept as soon as it ends. Inside one, an error spoils the rest: every statement after it is refused with "current transaction is aborted", and `COMMIT` then does a `ROLLBACK`. That is the point. Moving coins from Aiko to Ken is two `UPDATE`s, and either both happen or neither does. If only one happened, coins would be lost or made from nothing.

A `COMMIT` is safe on disk before it returns: PostgreSQL writes each change to its write-ahead log first. A power cut just after `COMMIT` keeps it all; one just before keeps none of it.

In psql the prompt shows where you are: `=#` outside a transaction, `*#` inside one, `!#` inside one that failed.

## example
Delete every row inside a transaction, look, then take it back:

```sql
CREATE TABLE wallets (name text PRIMARY KEY, coins int CHECK (coins >= 0));
INSERT INTO wallets VALUES ('Aiko', 100), ('Ken', 20);
BEGIN;
DELETE FROM wallets;
SELECT count(*) FROM wallets;
ROLLBACK;
SELECT * FROM wallets ORDER BY name;
```
```output
 count
-------
     0
(1 row)

 name | coins
------+-------
 Aiko |   100
 Ken  |    20
(2 rows)
```

## exercise
Write `transfer.sql`. It moves 30 coins from Aiko to Ken in a transaction that is kept. Then it tries to move 500 coins, adding to Ken first. Aiko has too few, so her `UPDATE` breaks the `CHECK`. End that one with `COMMIT` too. Last, show the wallets.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter, then `nvim transfer.sql` and Enter, then `i`. Start with `DROP TABLE IF EXISTS wallets;` and copy the example's `CREATE TABLE` and `INSERT`. Write the two moves and the `SELECT`. Press Esc, type `:wq`, press Enter, and run `psql -f transfer.sql`.

Predict first: how many coins does each have at the end? Then try it without `BEGIN` and `COMMIT` around the second move. How many coins does Ken have now?

```hint
Each move is BEGIN; an UPDATE that takes from Aiko; an UPDATE that gives to Ken; COMMIT. One UPDATE looks like: UPDATE wallets SET coins = coins - 30 WHERE name = 'Aiko';
```

```answer
transfer.sql:

DROP TABLE IF EXISTS wallets;
CREATE TABLE wallets (name text PRIMARY KEY, coins int CHECK (coins >= 0));
INSERT INTO wallets VALUES ('Aiko', 100), ('Ken', 20);
BEGIN;
UPDATE wallets SET coins = coins - 30 WHERE name = 'Aiko';
UPDATE wallets SET coins = coins + 30 WHERE name = 'Ken';
COMMIT;
BEGIN;
UPDATE wallets SET coins = coins + 500 WHERE name = 'Ken';
UPDATE wallets SET coins = coins - 500 WHERE name = 'Aiko';
COMMIT;
SELECT * FROM wallets ORDER BY name;

After the first move Aiko has 70 and Ken 50. The second move fails at Aiko's UPDATE, psql answers the COMMIT with ROLLBACK, and Ken's 500 are taken back: still Aiko 70, Ken 50.

Without BEGIN and COMMIT, Ken's UPDATE is kept on its own and only Aiko's fails: Ken has 550. Coins made from nothing.
```

## quiz
```quiz
q: Which statement keeps every change since BEGIN?
a: COMMIT
```
```quiz
q: Which statement throws away every change since BEGIN?
a: ROLLBACK
```
```quiz
q: A statement inside the transaction failed. What does psql answer to COMMIT?
a: ROLLBACK
```

## mistakes
- Typing on after an error inside a transaction: every statement says "current transaction is aborted, commands ignored until end of transaction block". Type `ROLLBACK;` and start again.
- Leaving a `BEGIN` without a `COMMIT`: when psql ends, the open transaction is rolled back and the changes are gone. Finish with `COMMIT;`.
- Running `psql -c "UPDATE a; UPDATE b"` and expecting the first to stay if the second fails: one `-c` string runs as one transaction, so one error keeps none of it. Use separate `-c` options or a file if that is not what you want.

## next
Next: `pg_dump`, which writes a whole table to a file, and psql, which puts it back.
