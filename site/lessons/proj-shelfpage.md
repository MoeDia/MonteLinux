---
id: proj-shelfpage
title: Project: a shelf page by hand
part: programming
order: 1030
minutes: 25
needs: [css-grid]
---
## idea
Nothing new here. You build a third page for your site: a shelf of the books you read. Each book is a card.

Build it in four pieces, and look at the page after each one.

- The frame: a new file, `shelf.html`, with the same head as `index.html`.
- The parts: the header with your seal and its alt text, a nav of three links, `main`, and the footer.
- The cards: three `article` elements in `main`, each a title and its author.
- The looks: a second stylesheet, `shelf.css`. It lays the cards out in a grid and draws each card's border in your seal's colour.

`style.css` stays as it is. The shelf page loads it first, then `shelf.css`. The browser reads both into one set of rules, so `shelf.css` can use the colour names that `style.css` sets on `:root`. Change `--accent` in `style.css`, and every page's borders follow.

```term custom property
a name for a value in CSS, such as --accent: #478061; var(--accent) reads it
```

The page itself already has a grid for header, `main` and footer. Inside `main`, the shelf's own grid places the cards. A grid can sit inside a grid.

## example
Two books as cards. A wide window shows them side by side; a narrow one stacks them.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Shelf</title>
  <style>
    .shelf {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr));
      gap: 1rem;
    }
    article { border: 2px solid #478061; }
  </style>
</head>
<body>
  <main class="shelf">
    <article><h2>Kokoro</h2><p>Natsume Soseki</p></article>
    <article><h2>The Tale of Genji</h2><p>Murasaki Shikibu</p></article>
  </main>
</body>
</html>
```

Save it as `cards.html` in `~/code/site` and open it with `firefox cards.html`. Press Ctrl+Shift+M for Firefox's responsive design mode and try a width of 700, then 400. A screen reader reads the words in the order the file gives them, whatever the grid does:

```bash
grep -o -E '<h2>[^<]*|<p>[^<]*' cards.html | cut -d '>' -f 2
```
```output
Kokoro
Natsume Soseki
The Tale of Genji
Murasaki Shikibu
```

## exercise
Press Super+Enter: a terminal opens. Type `cd ~/code/site` and press Enter. First predict: `shelf.css` will use `var(--accent)` but never sets `--accent` itself. Will the borders be red?

- Piece 1: Type `nvim shelf.html`. Copy the head of `index.html`, with the title Shelf. Under the `style.css` link, add a second link, to `shelf.css`. Copy the header and the footer too. In the nav, add a third link: Shelf, to `shelf.html`.
- Piece 2: In `main`, write three `article` elements, each an `h2` title and a `p` with the author: Kokoro by Natsume Soseki, The Tale of Genji by Murasaki Shikibu, The Sound of Waves by Yukio Mishima. Give `main` the class `shelf`. Save with Esc and `:wq`.
- Piece 3: Type `nvim shelf.css`. Write the `.shelf` rule from the example. Write an `article` rule: `border: 2px solid var(--accent);` and `padding: 0 1rem;`. Save.
- Piece 4: Type `firefox shelf.html`. Press Ctrl+Shift+M and try the widths 700 and 400. Press Ctrl+Shift+M again to leave.

Last, your other two pages do not link to the shelf yet. Add the link to the nav of `index.html` and `log.html`.

```hint
A page's stylesheets work as one. A custom property set on :root is inherited by every element of the page.
```

```answer
Yes, the borders are red: style.css sets --accent on :root, and shelf.css reads it.

shelf.html (your own name in h1, as in index.html):

<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width">
  <title>Shelf</title>
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="shelf.css">
</head>
<body>
  <header>
    <img src="seal.svg" alt="My red seal" width="64" height="64">
    <h1>Your name</h1>
    <nav><a href="index.html">Home</a> <a href="log.html">Log</a> <a href="shelf.html">Shelf</a></nav>
  </header>
  <main class="shelf">
    <article>
      <h2>Kokoro</h2>
      <p>Natsume Soseki</p>
    </article>
    <article>
      <h2>The Tale of Genji</h2>
      <p>Murasaki Shikibu</p>
    </article>
    <article>
      <h2>The Sound of Waves</h2>
      <p>Yukio Mishima</p>
    </article>
  </main>
  <footer>
    <p>Made by hand in Neovim.</p>
  </footer>
</body>
</html>

shelf.css:

.shelf {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr));
  gap: 1rem;
}

article {
  border: 2px solid var(--accent);
  padding: 0 1rem;
}

In index.html and log.html, the link goes in each nav, after Log:
<a href="shelf.html">Shelf</a>

To see which stylesheets each page loads:
grep -o 'href="[a-z]*\.css"' *.html
```

## quiz
```quiz
q: Which file sets the colour --accent?
a: style.css
```
```quiz
q: Which character picks a class in CSS?
a: a dot, as in .shelf
```
```quiz
q: Which part of each card holds the book's title?
a: the h2
```

## mistakes
- Writing `--accent: #478061` again in `shelf.css`: now there are two places to change the day you pick another red. Read the colour with `var(--accent)` instead.
- Forgetting the dot: `shelf { … }` picks an element named shelf, none exists, and nothing changes. Write `.shelf`.
- Copying the nav of `index.html` without the third link: the shelf page cannot be reached from itself. Add Shelf to every nav.

## next
Next, the shelf page gets a live part: its authors, counted by the database each time the page opens.
