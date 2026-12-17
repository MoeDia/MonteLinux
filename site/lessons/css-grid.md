---
id: css-grid
title: The whole page on a grid
part: programming
order: 1020
minutes: 25
needs: [css-flexbox]
---
## idea
Flexbox lays out one direction: a row, or rows that wrap. Grid lines up rows and columns at once, so it suits a whole page.

```term grid container
an element with `display: grid`; its children are placed in its rows and columns.
```

`grid-template-areas` draws the page in words. Each quoted string is one row, each word in it one cell. A child joins a cell by name with `grid-area`, so `footer { grid-area: bottom; }` puts the footer in the bottom row.

```term grid area
a named cell or block of cells, like "bottom"; a child joins it with `grid-area`.
```

`grid-template-rows` gives each row its height. `auto` fits the content. `1fr` is one share of the space left over: the main row takes it all, and pushes the footer down.

```term fr
one share of a grid's free space; `1fr 2fr` splits it into a third and two thirds.
```

`min-height: 100dvh` makes the page at least as tall as the window. dvh is a hundredth of the window's height, and it follows a phone's bar as it hides.

```term dvh
a hundredth of the window's height, as it is now: `100dvh` is the whole window.
```

Padding normally adds to an element's height, so a page of `100dvh` plus padding scrolls a little. `box-sizing: border-box` counts the padding inside the height.

Grid places the boxes; the words keep their HTML order. A screen reader reads that order, so write the HTML in the order it makes sense.

## example
A page cut into three named rows: top, middle, bottom.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <style>
    body {
      margin: 0;
      display: grid;
      grid-template-areas: "top" "middle" "bottom";
      grid-template-rows: auto 1fr auto;
      min-height: 100dvh;
    }
    header { grid-area: top; }
    main { grid-area: middle; }
    footer { grid-area: bottom; }
  </style>
</head>
<body>
  <header><h1>My shelf</h1></header>
  <main><p>Read slowly, one exercise a night.</p></main>
  <footer><p>Written by hand.</p></footer>
</body>
</html>
```

```output
"My shelf" at the top, the paragraph under it, and "Written by hand." on the window's last line, however tall the window is.
```

## exercise
In `~/code/web/style.css`:

- In the body rule, add `display: grid` and `grid-template-areas` with three rows: `"head"`, `"main"` and `"foot"`.
- Still in body, add `grid-template-rows: auto 1fr auto`, `min-height: 100dvh` and `box-sizing: border-box`.
- At the end, write three rules: `header` with `grid-area: head`, `main` with `grid-area: main`, `footer` with `grid-area: foot`.

Before you reload, guess: where does the footer sit on `index.html`, which is short?

Then press `Ctrl+Shift+M` and set the height, the second number, to 200: the text no longer fits. What does the page do?

```hint
`min-height` is a least, not a limit.
```

```answer
The body rule grows:

body {
  background: var(--bg);
  color: var(--text);
  max-width: 66ch;
  margin: 0 auto;
  padding: 1rem;
  line-height: 1.6;
  display: grid;
  grid-template-areas: "head" "main" "foot";
  grid-template-rows: auto 1fr auto;
  min-height: 100dvh;
  box-sizing: border-box;
}

And at the end:

header {
  grid-area: head;
}

main {
  grid-area: main;
}

footer {
  grid-area: foot;
}

On a short page the footer sits on the window's last line: the main row takes all the space between. At a height of 200 the page grows past the window and scrolls: min-height is a least, not a limit.

(The header rule from the last lesson can hold grid-area too; two header rules also work.)
```

## quiz
```quiz
q: Which unit is one share of a grid's free space?
a: `fr`
```

```quiz
q: Which property puts a child into a named cell?
a: `grid-area`
```

```quiz
q: `grid-template-rows: auto ___ auto;` makes the middle row take the space left over. What goes in the gap?
a: `1fr`
```

## mistakes
- A name in `grid-area` that `grid-template-areas` never draws: the browser adds a row and a column outside your map, and the page squeezes into two columns. Check the names match.
- `grid-template-areas: "head main foot"` as one string: that is one row of three columns, side by side. Each row needs its own quotes.
- `min-height: 100dvh` without `box-sizing: border-box`: the padding makes the page scroll by 2rem.

## next
Next, type that grows with the window, and rules nested inside rules.
