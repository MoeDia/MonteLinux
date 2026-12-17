---
id: json-and-csv
title: JSON and CSV
part: programming
order: 140
minutes: 13
needs: [files-writing, dictionaries]
---
## idea
Other programs cannot read your Python variables. They read text. Two plain text shapes are everywhere.

```term JSON
text with a fixed shape for data: braces for things, brackets for lists, double quotes around words.
```

```term CSV
a table as text: one row a line, the cells between commas.
```

`json.dumps` turns a value into JSON text. `json.loads` turns it back, with numbers still numbers.

The `csv` module reads one row at a time, as a list of cells. CSV has no types, so every cell is text, even 1914. Call `int()` when you need a number.

`csv.DictReader` uses the first row as the keys, so each later row becomes a dictionary. `json.dumps` can then write that list of dictionaries as one line of text that any language can read.

Open a CSV file with `newline=""`. The `csv` module then handles line breaks itself, even ones inside a cell.

## example
Open a terminal with `Super+Return` and go to your practice folder:

```bash
mkdir -p ~/code/python && cd ~/code/python
```

In `nvim shapes.py`, one book as JSON text and back, then a table read as CSV:

```python
import csv
import io
import json

book = {"title": "Kokoro", "year": 1914}
text = json.dumps(book)
print(text)
print(json.loads(text)["year"])
table = io.StringIO("title,year\nKokoro,1914\n")
print(list(csv.reader(table))[1])
```

```bash
python3 shapes.py
```

```output
{"title": "Kokoro", "year": 1914}
1914
['Kokoro', '1914']
```

Python ships a tool that lays JSON out readably:

```bash
python3 -m json.tool <<< '{"title": "Kokoro", "year": 1914}'
```

```output
{
    "title": "Kokoro",
    "year": 1914
}
```

## exercise
First, guess: in the example, what type is the year after `json.loads`, and what is it after `csv`?

Then, in `~/code/python`, make `books.csv` with three lines: `title,year`, `Kokoro,1914` and `Snow Country,1948`. Write `tojson.py`: import `csv` and `json`, open `books.csv` with `newline=""`, read it with `list(csv.DictReader(f))` into `books`, and print `json.dumps(books)`. Run it: one line of JSON.

Last, the years print in quotes: they are text. Copy the script with `cp tojson.py ints.py`, and in `ints.py` add a loop under the `books` line that turns each book's year into an `int`. Run it: do the quotes go?

```hint
json.loads gives back what dumps took. CSV has no types.
```

```answer
After json.loads the year is an int, 1914. After csv it is a str, '1914'.

tojson.py:

import csv
import json

with open("books.csv", newline="") as f:
    books = list(csv.DictReader(f))
print(json.dumps(books))

It prints:
[{"title": "Kokoro", "year": "1914"}, {"title": "Snow Country", "year": "1948"}]

In ints.py, under the books line, at the left edge:

for book in books:
    book["year"] = int(book["year"])

Now the years print without quotes: 1914 and 1948.
```

## quiz
```quiz
q: Which function turns a value into JSON text?
a: `json.dumps`
```

```quiz
q: What type is every CSV cell?
a: `str`, text, until you convert it.
```

```quiz
q: Which sign separates the cells in a CSV row?
a: A comma.
```

## mistakes
- Using single quotes in JSON. JSON only knows double quotes; let `json.dumps` write it for you.
- Expecting numbers from CSV. Every cell is text until you call `int()`.
- Opening a CSV file without `newline=""`. Cells that hold line breaks come out wrong.

## next
Next, where a script finds its files, with paths in code.
