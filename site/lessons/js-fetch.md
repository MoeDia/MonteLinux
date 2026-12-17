---
id: js-fetch
title: Fetch reads your books
part: programming
order: 1070
minutes: 25
needs: [js-first-module, json-and-csv]
---
## idea
JSON is data written as JavaScript writes it. `[ ]` holds an array, Python's list. `{ }` holds an object, Python's dictionary, its names in double quotes.

`fetch("books.json")` asks the server for a file. The answer takes time, so fetch gives a promise. `await` waits for it. In a module, await works at the top level.

```term promise
a value that comes later, like a server's answer; `await` waits for it.
```

The response is the server's answer. `response.json()` reads its body as JSON, also with await. A 404 is an answer too, so check `response.ok` first. `throw` stops the module with an error, like Python's raise:

```text
if (!response.ok) {
  throw new Error(`books.json: ${response.status}`);
}
```

```term response.ok
true when the server answered with a status from 200 to 299; a 404 is a response, but not ok.
```

`for (const book of books) { }` runs its lines once for each item, like Python's `for book in books`.

`document.createElement("li")` makes a new element, not yet on the page. `append` puts it inside another, as its last child.

Put data on the page with `textContent`, never with `innerHTML`. innerHTML reads its text as HTML, so a title that holds a tag becomes an element, and can run a script. That is XSS. textContent keeps every character as text.

```term XSS
cross-site scripting: text from someone else that your page runs as code.
```

## example
A JSON file beside the page, `books.json`:

```text
[
  {"title": "Kokoro", "author": "Natsume Soseki"},
  {"title": "Silence", "author": "Shusaku Endo"}
]
```

And a page whose module lists what it holds:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <script type="module">
    const response = await fetch("books.json");
    const books = await response.json();
    for (const book of books) {
      const item = document.createElement("li");
      item.textContent = `${book.title}, ${book.author}`;
      document.querySelector("#books").append(item);
    }
  </script>
</head>
<body>
  <h2>Reading</h2>
  <ul id="books"></ul>
</body>
</html>
```

Served with `python3 -m http.server 8000` and opened at `http://localhost:8000`:

```output
Reading

  • Kokoro, Natsume Soseki
  • Silence, Shusaku Endo
```

## exercise
In `~/code/web`, with the server running:

- Write `books.json`: an array of three objects with `title`, `author`, `pages` and `read`, the page you reached. Kokoro, Natsume Soseki: read 124 of 248. The Makioka Sisters, Junichiro Tanizaki: 53 of 530. Silence, Shusaku Endo: 201 pages, read `null`. Open `http://localhost:8000/books.json` to see it.
- In `index.html`, in main after the stamp, add `<h2>Reading</h2>` and `<ul id="books"></ul>`.
- At the end of `main.js`, fetch `books.json` with await, check `response.ok` as in the idea, read the body, and for each book append an li whose textContent is `${book.title}, ${book.author}: ${percent} %`, where `percent` is `Math.floor(book.read * 100 / book.pages)`.

Guess first: what does Silence say?

Then attack your own page. Change Kokoro's title to `<img src=x onerror=alert(1)>`, and in main.js change `textContent` to `innerHTML`. Reload. Whose code ran? Put textContent back and reload. Then put Kokoro back.

Last, rename `books.json` to `books.txt`, reload, and read the console (`Ctrl+Shift+K`). Does the stamp still count? Rename it back.

```answer
books.json:

[
  {"title": "Kokoro", "author": "Natsume Soseki", "pages": 248, "read": 124},
  {"title": "The Makioka Sisters", "author": "Junichiro Tanizaki", "pages": 530, "read": 53},
  {"title": "Silence", "author": "Shusaku Endo", "pages": 201, "read": null}
]

The end of main.js:

const response = await fetch("books.json");
if (!response.ok) {
  throw new Error(`books.json: ${response.status}`);
}
const books = await response.json();
const list = document.querySelector("#books");
for (const book of books) {
  const percent = Math.floor(book.read * 100 / book.pages);
  const item = document.createElement("li");
  item.textContent = `${book.title}, ${book.author}: ${percent} %`;
  list.append(item);
}

Silence says 0 %. In arithmetic JavaScript reads null as 0, where Python stops: None * 100 is a TypeError.

The attack: a box says 1. Code from a data file ran in your page. With textContent the list shows the title's letters, <img and all: the same data, only text.

The missing file: the console says "Uncaught Error: books.json: 404", your own words. The stamp still counts: its listener was set up above the fetch, before the module stopped.
```

## quiz
```quiz
q: Which word waits for a promise's value?
a: `await`
```

```quiz
q: Fill the gap: `response.___` is true for a status from 200 to 299.
a: `ok`
```

```quiz
q: Which property keeps data as text, never as HTML?
a: `textContent`
```

## mistakes
- await in a plain script, without `type="module"`: a SyntaxError, and nothing in the file runs.
- `response.json` without the brackets: that names the method and never calls it. Write `response.json()`.
- Single quotes in JSON, or a comma after the last item: `response.json()` fails with a SyntaxError. JSON wants double quotes and no trailing comma.

## next
Next, htmx: a link that swaps one part of the page.
