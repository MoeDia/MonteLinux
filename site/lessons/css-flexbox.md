---
id: css-flexbox
title: A row with flexbox
part: programming
order: 1010
minutes: 20
needs: [css-first-rules]
---
## idea
Block elements, like `p` and `h1`, stack one under the other. Links run along like words. `display: flex` makes an element a flex container: every child becomes an item in one row, and you space them.

```term flex container
an element with `display: flex`; its children, the flex items, line up in a row.
```

`gap` puts the same space between every two items, and none at the ends. The space lives in the CSS, so the HTML needs no spaces to look right.

```term gap
the space between items in a flex or grid container, never before the first or after the last.
```

Two more properties place the items. `align-items: center` lines them up on their middles, so a picture, a heading and a nav share one centre line, whatever their heights. `margin-left: auto` on one item pushes it as far right as it goes: the free space goes to that margin.

```term free space
the room left in a row after every item has taken its own.
```

```term align-items
where items sit across the row: start, center, end, or stretched to the tallest.
```

A flex item can be a flex container too. The header is a row of seal, name and nav; the nav is a row of links inside it.

When the row gets too narrow, the items squeeze. `flex-wrap: wrap` lets the last items drop to a new line instead.

One line in head makes narrow screens real. Without it a phone lays the page out about 980 pixels wide, then shrinks it all:

```html
<meta name="viewport" content="width=device-width">
```

```term viewport
the part of the page the window shows; on a phone without the viewport line, a made-up wide one.
```

## example
A nav whose links sit in a row, a space between each:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <style>
    nav { display: flex; gap: 1rem; }
  </style>
</head>
<body>
  <nav><a href="books.html">Books</a><a href="notes.html">Notes</a><a href="log.html">Log</a></nav>
</body>
</html>
```

There is no space between the links in the HTML. With the style, Firefox puts 1rem between them. With View, Page Style, No Style, they run together:

```output
BooksNotesLog
```

## exercise
In `~/code/web`:

- In `style.css`, under the `h1, h2` rule, write a `nav` rule: `display: flex`, `gap: 1rem`, `margin-left: auto`.
- Write a `header` rule: `display: flex`, `align-items: center`, `gap: 1rem`.
- In `index.html` and `log.html`, add the viewport line under the charset line.

Before you reload, guess: where do the seal, the name and the nav go?

Then press `Ctrl+Shift+M` in Firefox: Responsive Design Mode, the page as a small screen shows it. Type 400 in the width box at the top and press Enter. What happens to the name? Add `flex-wrap: wrap` to the header rule, save and reload. Which part moves, and why that one? Leave with `Ctrl+Shift+M`.

```hint
`margin-left: auto` on nav takes all the free space in the header's row.
```

```answer
The new rules in style.css:

nav {
  display: flex;
  gap: 1rem;
  margin-left: auto;
}

header {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
}

In both pages' head, under the charset line:

  <meta name="viewport" content="width=device-width">

Seal, name and nav become one row on one centre line. The seal and the name sit left; the nav goes to the right edge.

At 400 pixels without wrap, the row squeezes and the name breaks over two lines. With wrap, the last item, the nav, drops to its own line first.
```

## quiz
```quiz
q: Which property puts the same space between flex items?
a: `gap`
```

```quiz
q: Which value of display makes an element's children line up in a row?
a: `flex`
```

```quiz
q: Fill the gap: `margin-left: ___;` pushes an item to the right end.
a: `auto`
```

## mistakes
- `display: flex` on each link instead of on nav: every link becomes a block of its own, and they do not form one row. Put it on the parent.
- A gap with no unit, `gap: 1`: the browser drops it, and the items touch. Write `1rem`.
- Spaces typed between links to space them: the space then comes from the HTML, not the CSS, and changes with the font. Use `gap`.

## next
Next, grid, and the whole page laid out in rows.
