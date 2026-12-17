---
id: sql-backups
title: pg_dump keeps a copy, psql puts it back
part: programming
order: 470
minutes: 25
needs: [sql-transactions]
---
## idea
`pg_dump` writes a database, or with `-t` one table, as a file of SQL: the `CREATE TABLE`, the rows, then the keys. Reading that file with psql makes it all again. `createdb` makes a new, empty database and `dropdb` removes one; `psql -d` chooses which database to talk to. Inside psql, `\!` runs the rest of the line in the shell, so the example stays in one psql.

```term pg_dump
pg_dump -t table -f file.sql: the table, written as SQL into a file.
```
```term restore
psql -d database -f file.sql: run a dump to make its tables again.
```

A backup you never put back is a hope, not a backup. Restoring into a new database is the proof.

The file holds the table as it was the moment `pg_dump` began, even if rows change while it writes: it reads inside one transaction. Near the top come `SET` lines that make the restore act the same everywhere. A `\restrict` line opens the file and `\unrestrict` ends it: between them, psql obeys no other backslash command. The rows come as one `COPY`, much faster than an `INSERT` for each, and the primary key is added after them.

`pg_dump -Fc` writes a compressed file instead, read back by `pg_restore`. The plain SQL file is one you can read in Neovim.

## example
Dump a table to a file, then put it back into a new, empty database:

```sql
DROP TABLE IF EXISTS books;
CREATE TABLE books (id int PRIMARY KEY, title text NOT NULL, year int);
INSERT INTO books VALUES (1, 'Kokoro', 1914), (2, 'Botchan', 1906);
\! pg_dump -t books -f books-backup.sql
\! dropdb --if-exists restored
\! createdb restored
\! psql -X -q -d restored -f books-backup.sql >/dev/null
\! psql -X -d restored -c 'SELECT * FROM books'
```
```output
 id |  title  | year
----+---------+------
  1 | Kokoro  | 1914
  2 | Botchan | 1906
(2 rows)
```

## exercise
Make a table of five books with a script, back it up, and prove the backup by restoring it into a new database.

If `sudo sv status postgresql18` says down, start it with `sudo sv up postgresql18`. Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/sql && cd ~/code/sql` and press Enter.

1. `nvim five.sql`: write `DROP TABLE IF EXISTS books;`, then a `books` table with an `id` primary key, a `title` and a `year`, and an `INSERT` of five books. Save with Esc, `:wq`, Enter.
2. `nvim backup.sh`: on one line `psql -X -q -f five.sql`, on the next a `pg_dump` of `books` into `books-backup.sql`. Save, then run `bash backup.sh`.
3. Prove it, each line followed by Enter: `dropdb --if-exists restored`, `createdb restored`, `psql -d restored -f books-backup.sql`, and last `psql -d restored -c "SELECT count(*) FROM books"`.

Then predict, and try: run `psql -f books-backup.sql` into your own database, where `books` is still there. What does the restore say?

```hint
-d restored tells psql which database to read the dump into. A count of 5 is the proof.
```

```answer
five.sql:

DROP TABLE IF EXISTS books;
CREATE TABLE books (id int PRIMARY KEY, title text NOT NULL, year int);
INSERT INTO books VALUES
  (1, 'Musashi', 1935), (2, 'Kokoro', 1914), (3, 'Botchan', 1906),
  (4, 'I Am a Cat', 1905), (5, 'Rashomon', 1915);

backup.sh:

psql -X -q -f five.sql
pg_dump -t books -f books-backup.sql

The last command answers count 5.

Restoring into your own database, where books still exists, gives errors: relation "books" already exists, duplicate key value, and multiple primary keys for table "books" are not allowed. All three have one cause: the table is already there.
```

## quiz
```quiz
q: Which program writes a table out as a file of SQL?
a: pg_dump
```
```quiz
q: Which program makes a new, empty database?
a: createdb
```
```quiz
q: Which short psql option chooses the database to talk to?
a: -d
```

## mistakes
- Restoring into a database that still has the table: three errors appear, "already exists", "duplicate key value" and "multiple primary keys". Restore into a new database, or dump with `--clean --if-exists` so the file drops the table first.
- Taking a row reading `set_config` during a restore for an error: it is one of the dump's own `SET` lines. `psql -q` does not hide it; `>/dev/null` does.
- Seeing "pg_dump: error: no matching tables were found" and trying again: the name after `-t` is not a table in this database. Look with `psql -c '\dt'`.

## next
Next: psycopg, which talks to PostgreSQL from Python, with the values kept apart from the SQL.
