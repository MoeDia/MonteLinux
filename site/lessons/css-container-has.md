---
id: css-container-has
title: Parts that fit where they are
part: programming
order: 1050
minutes: 25
needs: [css-fluid-type]
---
## idea
A media query asks about the window. A container query asks about the box a part sits in. The same card can sit in a wide main or a narrow side column, and fit each.

```term container query
`@container (width > 25rem) { rules }`: the rules apply while the nearest container is over 25rem wide.
```

A container is an element you name as one. `container-type: inline-size` makes main a container: the rules inside `@container` then read main's width, not the window's.

```term container-type
`inline-size` makes an element a container whose width the `@container` rules inside it can read.
```

Why not a media query? Your main is never wider than 66ch, however wide the window. A media query would ask the window and guess. The container query asks main itself, so the cards change exactly where they stop fitting.

`:has()` picks an element by what it holds. `article:has(img)` is an article with an image inside. Other selectors only go down, to elements inside. `:has()` looks inside and styles the outer element, or one beside it.

```term :has()
picks an element by what is inside it: `article:has(img)` is an article holding an image.
```

```term transition
how a property moves to its new value: `transition: rotate 0.2s` turns over a fifth of a second.
```

```term :focus-visible
picks the element the keys are on, when the browser shows it, as it does after Tab.
```

## example
A card that lays out by its own box, and a heading coloured because its card holds words:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <style>
    main { container-type: inline-size; }
    @container (width > 25rem) {
      article { display: grid; grid-template-columns: 6rem 1fr; }
    }
    article:has(p) h2 { color: #478061; }
  </style>
</head>
<body>
  <main>
    <article><h2>Kokoro</h2><p>Natsume Soseki, 1914.</p></article>
  </main>
</body>
</html>
```

```output
In a wide window, "Kokoro" in red on the left, the author to its right. Narrow the window below 25rem and the author moves under the title.
```

## exercise
In `~/code/web/style.css`:

- In the `main` rule, add `container-type: inline-size`.
- At the end, write `@container (width > 25rem)` holding an `article` rule: `display: grid`, `grid-template-columns: 6rem 1fr`, `gap: 1rem`, `align-items: baseline`.
- Inside the header rule, after the nested nav, add two rules: `img` with `transition: rotate 0.2s`, and `&:has(nav a:hover) img` with `rotate: -12deg`.

Open `log.html` in Firefox. Guess first: where does Day 1 sit, and what does the seal do when the pointer is on Log? Then open Responsive Design Mode with `Ctrl+Shift+M` and set the width to 400.

Last, click the page beside the text and press Tab until Log is picked. The seal stays still: your rule only knows the pointer. Change `a:hover` to `a:is(:hover, :focus-visible)`, save, reload and press Tab again.

```answer
The parts that changed in style.css:

header {
  ...the rules from before, then:

  img {
    transition: rotate 0.2s;
  }

  &:has(nav a:is(:hover, :focus-visible)) img {
    rotate: -12deg;
  }
}

main {
  grid-area: main;
  container-type: inline-size;
}

@container (width > 25rem) {
  article {
    display: grid;
    grid-template-columns: 6rem 1fr;
    gap: 1rem;
    align-items: baseline;
  }
}

In a wide window, Day 1 sits on the left with its words to the right. The seal turns back 12 degrees over 0.2 s while the pointer is on a nav link, and returns when it leaves. At 400 pixels main is under 25rem, so the day sits on top again.

With :is(:hover, :focus-visible), a link under the pointer or under the keys turns the seal.
```

## quiz
```quiz
q: Which property makes an element a container?
a: `container-type`
```

```quiz
q: Fill the gap: `article:___(img)` picks an article holding an image.
a: `has`
```

```quiz
q: Which at-rule asks about a container's width?
a: `@container`
```

## mistakes
- `@container` with no `container-type` above it: no container is found, and the rules never apply.
- `container-type` on the article itself: an article's rules ask about its parent container, never about itself. Put it on main.
- Motion for everyone: a reader who set reduced motion can be spared it with `@media (prefers-reduced-motion: no-preference)` around the transition.
- `nav a:hover img` for the seal: that picks an image inside the link, and there is none. `:has()` reaches the seal beside it.

## next
Next, JavaScript: your first module and one click.
