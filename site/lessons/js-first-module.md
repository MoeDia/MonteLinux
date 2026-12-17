---
id: js-first-module
title: Your first module, one click
part: programming
order: 1060
minutes: 25
needs: [css-first-rules, http-basics]
---
## idea
JavaScript is the language the browser runs. A module is JavaScript loaded with `<script type="module">`, in the page or in a file of its own. It waits until the page is read, then runs once, top to bottom.

```term module
JavaScript loaded with `type="module"`: it runs once the page is read, and can import other modules.
```

`const` names a value you never assign again. `let` names one you will, like a counter. Start with const; use let only when you must.

`document.querySelector("#count")` finds the first element a CSS selector picks: `#count` picks `id="count"`. Its `textContent` is its text. Set it, and the page shows the new words.

```term querySelector
finds the first element a CSS selector picks: `document.querySelector("#count")`.
```

Backticks make a template: `${shelf.length}` puts a value into the text.

An event is something that happens to an element: a click, a key. `button.addEventListener("click", () => { … })` runs the lines between the braces on every click of the button. `() => { … }` is an arrow function: lines kept to run later.

A page opened as a file has no origin, so Firefox refuses to load modules from it. A small local server gives it one, `http://localhost:8000`. Python has one built in.

```term origin
where a page comes from: scheme, host and port, like `http://localhost:8000`; a file has none.
```

JavaScript does one thing at a time. A click waits in a queue until the lines now running are done; then the event loop takes the next thing.

```term event loop
the browser's round: take one thing from the queue (a click, an answer), run it whole, take the next.
```

## example
A module that finds a paragraph and writes into it:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <script type="module">
    const shelf = ["Kokoro", "Snow Country", "Kusamakura"];
    const line = document.querySelector("#count");
    line.textContent = `${shelf.length} books on the shelf.`;
  </script>
</head>
<body>
  <p id="count">No script ran.</p>
</body>
</html>
```

Serve the folder from a second terminal, and leave it running until you press `Ctrl+C`:

```bash
cd ~/code/web
python3 -m http.server 8000
```

Then open `http://localhost:8000/try.html` in Firefox (if you saved the example as `try.html`):

```output
3 books on the shelf.
```

## exercise
In `~/code/web`:

- In `index.html`, in head below the stylesheet link, add `<script type="module" src="main.js"></script>`.
- In main, add a paragraph: `<button type="button" id="stamp">Stamp the day</button>`, a space, then `<output id="count">Not stamped yet.</output>`.
- Write `main.js`: find both elements with const and querySelector, named `button` and `note`. Add `let stamps = 0;`. Then a click listener on button that adds 1 to stamps and sets note's textContent to `Stamps: ${stamps}`.

With the server running, open `http://localhost:8000`. Press `Ctrl+Shift+E` for the Network panel and tick Disable Cache, so each reload reads your newest files. Reload and click three times. Guess: what does it say after one more reload?

Then press Tab until the button is picked, and press Space, then Enter. Does it count? Would a `<span>` with the same listener?

Last, in the console (`Ctrl+Shift+K`), type `setTimeout(() => console.log("later"), 0); console.log("now")` and press Enter. Guess first: which word comes first?

```answer
main.js:

const button = document.querySelector("#stamp");
const note = document.querySelector("#count");
let stamps = 0;

button.addEventListener("click", () => {
  stamps = stamps + 1;
  note.textContent = `Stamps: ${stamps}`;
});

After a reload it says "Not stamped yet." again. A reload starts the page fresh: stamps is 0 until you click. A variable lives as long as the page.

A button takes keys by itself: Tab stops on it, Space and Enter click it. A span is only text: no Tab stop, no keys, and a screen reader never calls it a button.

"now" comes first. setTimeout puts its line in the queue, even for 0 milliseconds; the event loop takes it when the running lines are done.
```

## quiz
```quiz
q: Which word names a value you change later?
a: `let`
```

```quiz
q: Which method finds the first element a CSS selector picks?
a: `querySelector`
```

```quiz
q: Why does the page need `python3 -m http.server` to run its module?
a: A page opened as a file has no origin, and Firefox refuses its modules. The server gives it one.
```

## mistakes
- No `type="module"`: a script in head runs before the body is read, finds nothing, and querySelector gives null.
- `const stamps = 0;` then `stamps = stamps + 1`: a TypeError, as you cannot assign to a const. Use let for a counter.
- `querySelector("stamp")` without the `#`: that looks for a `<stamp>` element, finds none, and gives null.
- Opening `index.html` as a file, not through the server: the module never runs. Open `http://localhost:8000`.

## next
Next, fetch reads a JSON file, and the page shows your books.
