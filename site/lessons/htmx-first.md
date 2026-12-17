---
id: htmx-first
title: htmx swaps a part
part: programming
order: 1080
minutes: 25
needs: [js-fetch]
---
## idea
htmx is one JavaScript file that reads attributes. You write no script: the attributes say what to ask the server for and where the answer goes.

```term htmx
a script that lets any element ask the server for HTML and put it into the page.
```

`hx-get="today.html"` asks the server for `today.html`. `hx-trigger` says when: `load` means as the page loads. Left out, a link or a button asks on a click.

What comes back goes into the element itself, by default. `hx-target` names another element, with a CSS selector. `hx-select` keeps only one part of the answer, also by a selector. `hx-swap` says how it goes in: `innerHTML`, the default, fills the target; `outerHTML` replaces the target whole.

```html
<a href="log.html" hx-get="log.html" hx-select="main" hx-target="main" hx-swap="outerHTML">Log</a>
```

This link fetches `log.html`, keeps its main and puts it where your main is. The header and the seal stay. The href stays too: without JavaScript the link still opens `log.html`.

Each htmx request carries a header, `HX-Request: true`, so a server can tell a part of a page is asked for.

Here htmx comes into your site as a copy, not from another company's server. A copy works offline and changes only when you change it. You check its bytes against the hash htmx.org publishes.

```term hash
a short fingerprint of a file's bytes; one changed byte gives a different one.
```

```term integrity
`integrity="sha384-HASH"` on a script: the browser runs it only if its bytes have that hash.
```

## example
A page asks for a second file and puts it inside its section, with no script of its own. `today.html`:

```html
<p>Day 3: one part of the page, swapped.</p>
```

The page:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My log</title>
  <script src="htmx.min.js"></script>
</head>
<body>
  <h1>My log</h1>
  <section hx-get="today.html" hx-trigger="load">Not here yet.</section>
</body>
</html>
```

Served with `python3 -m http.server 8000`, once htmx has run:

```output
My log

Day 3: one part of the page, swapped.
```

## exercise
In `~/code/web`, fetch htmx 2.0.11 once, from the address htmx.org's install page gives, and print its hash:

```bash
python3 -c "import urllib.request as u; u.urlretrieve('https://cdn.jsdelivr.net/npm/htmx.org@2.0.11/dist/htmx.min.js', 'htmx.min.js')"
cksum -a sha384 --base64 --untagged htmx.min.js
```

htmx.org gives this hash for 2.0.11: `2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg`. Compare it with yours, every character. (If your `cksum` refuses these options, read `cksum --help`.)

Then:

- In `index.html`, in head above main.js, add `<script src="htmx.min.js" integrity="sha384-HASH"></script>`, with the hash in place of `HASH` and no space.
- Give the Log link in nav the four attributes from the idea.

With the server running, open `http://localhost:8000` and reload. Guess first: when you click Log, does the address change?

Then change one character of the hash, save, reload, and click Log. What happens now? Put the hash back.

Last, open the Network panel (`Ctrl+Shift+E`), click Log, and click `log.html` in the list. What does `HX-Request` say under Request Headers?

```hint
htmx swaps one part and never leaves the page.
```

```answer
The head and the nav of index.html:

  <script src="htmx.min.js" integrity="sha384-2OatzQy1H+Zd/IIrjr1TcuDGqLXeHhbooAyJY1KdQMKnr4LZ22k31GBLdYKHmVjg"></script>
  <script type="module" src="main.js"></script>

  <nav><a href="index.html">Home</a> <a href="log.html" hx-get="log.html" hx-select="main" hx-target="main" hx-swap="outerHTML">Log</a></nav>

The address still says localhost:8000: htmx swapped one part and stayed on the page. The tab says Log, though: htmx takes the title from the answer.

With a wrong hash the browser runs no htmx, and the console names the integrity check. The click then opens log.html as a plain link does.

The request header says HX-Request: true.
```

## quiz
```quiz
q: Which attribute keeps only one part of the answer?
a: `hx-select`
```

```quiz
q: Fill the gap: `hx-swap="___"` replaces the target itself.
a: `outerHTML`
```

```quiz
q: Which attribute makes the browser check a script's bytes?
a: `integrity`
```

## mistakes
- `hx-target="main"` without `hx-select`: the whole of `log.html` goes inside main, a second header and footer with it.
- Opening `index.html` as a file, without the server: the request for `log.html` is refused, and nothing swaps. Open `http://localhost:8000`.
- A space or a line break inside the hash: it never matches, and htmx never runs.

## next
Next, your own server answers htmx, from the bookshelf database.
