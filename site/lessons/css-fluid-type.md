---
id: css-fluid-type
title: Type that grows, rules that nest
part: programming
order: 1040
minutes: 25
needs: [css-grid]
---
## idea
`clamp(min, preferred, max)` gives a value that moves between two walls. The browser uses the preferred value, unless it falls below min or above max.

```term clamp()
a value held between a minimum and a maximum: `clamp(1.75rem, 1.25rem + 1.5vw, 2.25rem)`.
```

`1.25rem + 1.5vw` grows with the window: vw is a hundredth of its width. On a phone the title stops at 1.75rem, on a wide screen at 2.25rem, and in between it grows smoothly. No media query, no jumps.

```term vw
a hundredth of the window's width; 1.5vw is 28.8px on a 1920px screen.
```

```term rem
the root's font size, 16px unless the reader changes it; type in rem grows with their setting.
```

The rem part matters. When someone sets a bigger font size in the browser, rem grows with it and vw does not. A size in vw alone would ignore that setting.

Nesting puts a rule inside another. `header { a { color: red; } }` styles the links inside header only, and reads like the HTML it styles.

```term nesting
a rule written inside another rule; it applies to elements inside the outer rule's elements.
```

`&` stands for the outer rule's selector. `&:hover` inside `a` means `a:hover`: a link under the pointer.

When two rules set the same property, the cascade chooses. Your rule beats the browser's own. Of two rules of yours, the more specific selector wins; of two equal ones, the later.

```term cascade
how CSS picks one value when several rules set it: whose rule, how specific, which comes last.
```

## example
A title that grows with the window, its rule holding the link rule inside:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <style>
    header {
      h1 { font-size: clamp(1.75rem, 1.25rem + 1.5vw, 2.25rem); }
      a { color: #478061; &:hover { text-decoration: none; } }
    }
  </style>
</head>
<body>
  <header><h1>My shelf</h1><a href="log.html">Log</a></header>
</body>
</html>
```

```output
The heading grows as you widen the window, then stops. The Log link is red, and its underline goes away under the pointer.
```

Where does it stop? `1.25rem + 1.5vw` reaches 2.25rem when 1.5vw is 16px: a window about 1067px wide. Below about 533px it holds at 1.75rem.

## exercise
In `~/code/web/style.css`:

- Replace the `h1, h2` rule with an `h1` rule: `font-size: clamp(1.75rem, 1.25rem + 1.5vw, 2.25rem)`, color from `--accent`, `margin: 0`, `line-height: 1.2`. Keep an `h2` rule with the seal colour.
- Your file has a `header` rule (maybe two) and a `nav` rule. Make them one header rule holding everything they set, with the nav rule nested inside it, indented two spaces. Delete the old ones.
- Inside the nested nav rule, nest an `a` rule: color from `--accent`, `text-underline-offset: 0.25em`, and inside it `&:hover` with `text-decoration: none`.

Open Responsive Design Mode with `Ctrl+Shift+M` and try the widths 400, 800 and 1200: watch the title.

Guess first: after nesting, does anything on the page move? And why did the nav's links keep the browser's blue until you wrote the `a` rule?

```hint
`color` passes down from body, but the browser has its own rule for links.
```

```answer
style.css, the parts that changed:

h1 {
  font-size: clamp(1.75rem, 1.25rem + 1.5vw, 2.25rem);
  color: var(--accent);
  margin: 0;
  line-height: 1.2;
}

h2 {
  color: var(--accent);
}

header {
  display: flex;
  align-items: center;
  gap: 1rem;
  flex-wrap: wrap;
  grid-area: head;

  nav {
    display: flex;
    gap: 1rem;
    margin-left: auto;

    a {
      color: var(--accent);
      text-underline-offset: 0.25em;

      &:hover {
        text-decoration: none;
      }
    }
  }
}

Nothing moves after nesting: the same rules pick the same elements. Only the file is shorter, and every header rule sits in one place.

The links stayed blue because a colour passed down from body loses to any rule that names the element itself, and the browser has its own rule for links. Only your own a rule beats it.
```

## quiz
```quiz
q: What does vw count a hundredth of?
a: The window's width.
```

```quiz
q: Fill the gap: `&___` inside `a { }` means a link under the pointer.
a: `:hover`
```

```quiz
q: Which function holds a value between a minimum and a maximum?
a: `clamp()`
```

## mistakes
- clamp with min above max: the size never moves from min. Put the smaller value first.
- A size in vw only: the reader's own font setting no longer reaches the title. Add a rem part.
- Nesting nav under header, then keeping the old top-level nav rule: two rules for one thing again. Delete the old one.
- `a { color: red; }` at the end of the file changes no nav link: `header nav a` names three elements, so it is more specific and wins.

## next
Next, container queries and `:has()`: parts that fit where they are.
