---
id: sql-indexes-explain
title: An index, and EXPLAIN showing the plan
part: programming
order: 450
minutes: 25
needs: [sql-group-by]
---
## idea
`EXPLAIN` shows the plan: how the database will find the rows, without running the query. A **Seq Scan** reads every row and keeps the ones that pass the Filter. An index is a sorted list of one column's values, each pointing at its row. An **Index Scan** looks the value up and reads only that row.

```term database index
CREATE INDEX name ON table (column): a sorted lookup for that column.
```
```term EXPLAIN
EXPLAIN query shows the plan; EXPLAIN ANALYZE query runs it and adds the real rows and times.
```

In the example, `generate_series(1, 100000)` makes the numbers 1 to 100000, one row each; `n % 40` is the remainder after dividing by 40. `ANALYZE` looks over the table's rows, a sample when there are many, so the planner guesses well how many rows a condition keeps. `COSTS OFF` hides the planner's cost guesses, so the plan stays short.

An index is not free. Every `INSERT` and `UPDATE` must change it too, and it takes room on disk. When most rows match, as in `WHERE id > 50`, the planner reads the whole table instead: one pass is cheaper than a lookup for each row. A `PRIMARY KEY` and a `UNIQUE` column get an index of their own; you only make the others.

## example
A table of 100000 readings, asked for one row: first without an index, then with one.

```sql
CREATE TABLE readings (id int, temp int);
INSERT INTO readings SELECT n, n % 40 FROM generate_series(1, 100000) n;
ANALYZE readings;
EXPLAIN (COSTS OFF) SELECT temp FROM readings WHERE id = 500;
CREATE INDEX readings_id ON readings (id);
EXPLAIN (COSTS OFF) SELECT temp FROM readings WHERE id = 500;
```
```output
      QUERY PLAN
----------------------
 Seq Scan on readings
   Filter: (id = 500)
(2 rows)

                QUERY PLAN
------------------------------------------
 Index Scan using readings_id on readings
   Index Cond: (id = 500)
(2 rows)
```

## exercise
Write `find.sql`: it makes the readings, adds an index named `readings_id` on `id`, and shows the plan for the temp of id 500.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter. Type `nvim find.sql` and press Enter, then `i`. Start with `DROP TABLE IF EXISTS readings;`, then copy the example's `CREATE TABLE`, `INSERT` and `ANALYZE`. Add the index, then the `EXPLAIN (COSTS OFF)`. Press Esc, type `:wq`, press Enter, and run `psql -f find.sql`.

Then predict, and try: ask `EXPLAIN` about `WHERE id > 50` instead. Does the database still use the index, when nearly every row matches?

```hint
The index comes after the rows are in, and the EXPLAIN after the index.
```

```answer
find.sql:

DROP TABLE IF EXISTS readings;
CREATE TABLE readings (id int, temp int);
INSERT INTO readings SELECT n, n % 40 FROM generate_series(1, 100000) n;
ANALYZE readings;
CREATE INDEX readings_id ON readings (id);
EXPLAIN (COSTS OFF) SELECT temp FROM readings WHERE id = 500;

The plan's first line reads: Index Scan using readings_id on readings.

For WHERE id > 50 the plan is a Seq Scan again: nearly every row matches, so reading the table once is cheaper.

To see the difference in time, open psql and run EXPLAIN ANALYZE on the query before and after the index. Without it, Rows Removed by Filter is 99999; with it, the Execution Time drops to a small fraction.
```

## quiz
```quiz
q: Which word shows the plan without running the query?
a: EXPLAIN
```
```quiz
q: Which plan reads every row of the table?
a: Seq Scan
```
```quiz
q: Which statement makes a sorted lookup for one column?
a: CREATE INDEX
```

## mistakes
- Writing `WHERE id + 0 = 500`: the index is on `id`, not on `id + 0`, so the plan is a Seq Scan again. Keep the column bare in the condition.
- Treating a Seq Scan on a table of five rows as a bug: the whole table fits in one disk page, so reading it all is the fastest way. Indexes pay off on big tables.
- Running `EXPLAIN ANALYZE` on an `UPDATE` or `DELETE` to look at it: it really runs the query and changes the rows. Use plain `EXPLAIN`, or wrap it in `BEGIN` and `ROLLBACK`.

## next
Next: `BEGIN`, `COMMIT` and `ROLLBACK`, so a change of several steps happens all at once or not at all.
