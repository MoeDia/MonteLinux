---
id: proj-shelf
title: Project: the bookshelf by decade
part: programming
order: 370
minutes: 25
needs: [cli-arguments]
---
## idea
Nothing new today. You build one small program from the last few lessons. It uses a dictionary of lists, a file read, a file written, a path and a command-line argument.

The program reads a table of books, groups the titles by decade, prints one line a decade, and can save the groups as JSON.

Five ideas work together. A path names the file, and `Path` opens it. The `with` block closes the file when the loop is done. `csv.DictReader` hands each row over as a dictionary, so `row["year"]` reads by name. A dictionary of lists keeps many titles under one decade, and `setdefault` makes the empty list the first time a decade is seen. `argparse` turns the words after the script name into `args`, so the same program serves any table.

Build it in three pieces and run after each one:

- Read the table: open the path from the command line and loop over its rows.
- Group: a dictionary whose keys are decades and whose values are lists of titles.
- Print the groups in order, then write the JSON when `--out` is given.

## example
One list per key, made on first use. Run `mkdir -p ~/code/python && cd ~/code/python`, then save this as `groups.py`:

```python
shelves = {}
shelves.setdefault("1910s", []).append("Kokoro")
shelves.setdefault("1910s", []).append("Rashomon")
print(shelves)
```

Run `python3 groups.py`:

```output
{'1910s': ['Kokoro', 'Rashomon']}
```

## exercise
In the same folder, save this table as `books.csv`:

```text
title,year
Kokoro,1914
Snow Country,1948
Botchan,1906
Rashomon,1915
No Longer Human,1948
```

Then build `shelf.py` in three pieces.

Piece 1: import `argparse`, `csv`, `json` and `Path` from `pathlib`. Make a parser with one argument, `path`. Open the path with `newline=""`, loop over `csv.DictReader(f)` and print each title. Run `python3 shelf.py books.csv`: five titles.

Piece 2: make `shelves = {}` before the loop. For each row, work out the decade with `f"{row['year'][:3]}0s"` and add the title to that decade's list. After the loop, print each decade in sorted order with its titles joined by `", "`.

Piece 3: add an option `--out`. When it is given, write the dictionary as JSON to that path and print `wrote` and the path. Run `python3 shelf.py books.csv --out shelf.json`, then `cat shelf.json`.

Then predict: what happens with `python3 shelf.py nope.csv`?

```hint
The decade and setdefault lines go inside the for loop; the printing loop comes after it, at the left edge.
```

```answer
import argparse
import csv
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("path")
parser.add_argument("--out")
args = parser.parse_args()

shelves = {}
with Path(args.path).open(newline="") as f:
    for row in csv.DictReader(f):
        decade = f"{row['year'][:3]}0s"
        shelves.setdefault(decade, []).append(row["title"])

for decade in sorted(shelves):
    print(decade, ", ".join(shelves[decade]))

if args.out:
    Path(args.out).write_text(json.dumps(shelves))
    print("wrote", args.out)

python3 shelf.py books.csv --out shelf.json prints:
1900s Botchan
1910s Kokoro, Rashomon
1940s Snow Country, No Longer Human
wrote shelf.json

shelf.json holds the groups in the order they were first seen:
{"1910s": ["Kokoro", "Rashomon"], "1940s": ["Snow Country", "No Longer Human"], "1900s": ["Botchan"]}

With nope.csv, the traceback ends in FileNotFoundError: [Errno 2] No such file or directory: 'nope.csv'
```

## quiz
```quiz
q: What does shelves.setdefault(decade, []) do the first time a decade is seen?
a: It stores an empty list under that decade and returns it.
```
```quiz
q: Where does args.path come from?
a: The command line: the first word after the script name.
```
```quiz
q: What does json.dumps give back?
a: A string.
```

## mistakes
- Opening the file without `newline=""`: the csv module may read line breaks inside a cell wrongly. Open CSV files with `newline=""`, as the csv docs say.
- Putting the printing loop inside the reading loop: every decade prints again on every row. Put it after the loop, at the left edge.
- Passing the dictionary straight to `write_text`: it fails with a `TypeError`, because it needs a string. Turn it into JSON text with `json.dumps` first.

## next
Next: big-O, how a program's work grows with the size of its input.
