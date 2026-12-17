---
id: css-first-rules
title: A first stylesheet
part: programming
order: 1000
minutes: 25
needs: [html-links-images]
---
## idea
HTML says what a page is; CSS says how it looks. The words stay the same when the looks change.

```term CSS
the language of a page's looks: colours, sizes, spaces, where each part sits.
```

```term rule
a selector and its declarations in braces, like `h1 { color: red; }`.
```

A rule picks elements with its selector, here `h1` or `body`. Inside the braces, each declaration is a property, a colon, a value and a semicolon.

```term selector
the part before the braces that picks which elements a rule styles.
```

```term declaration
one property and its value, like `color: red;`.
```

`:root` picks the page's root, the html element. Names that start with two dashes are your own: custom properties. Set them once on `:root`, and `var(--accent)` reads them anywhere on the page.

```term custom property
a value you name yourself, like `--accent: #478061`, read anywhere with `var(--accent)`.
```

A `<style>` element styles its own page only. A site keeps its rules in one file, `style.css`, and each page joins it with a link in its head: `<link rel="stylesheet" href="style.css">`. Change one line there, and every page follows.

```term stylesheet
a file of CSS rules, like style.css, that many pages share.
```

A media query holds rules for one condition only. `@media (prefers-color-scheme: dark) { … }` holds rules for a reader whose system is dark. This PC is dark, so Firefox will likely use those rules first.

## example
A page with its looks in a style element. Save it as `~/code/web/try.html` and open it with `firefox try.html`:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
  <style>
    :root { --text: #252525; --bg: #f5f5f5; --accent: #478061; }
    body { background: var(--bg); color: var(--text); }
    h1 { color: var(--accent); }
  </style>
</head>
<body>
  <h1>My shelf</h1>
  <p>Read slowly, one exercise a night.</p>
</body>
</html>
```

```output
A pale page, the heading "My shelf" in red, the paragraph in dark brown.
```

To see the same page without any CSS, press `Alt` in Firefox to show the menu bar, then View, Page Style, No Style. The words stay; only the looks go.

## exercise
In `~/code/web`, write `style.css`:

- A `:root` rule naming three colours: `--bg` as `#f5f5f5`, `--text` as `#252525`, `--accent` as `#478061`.
- A `body` rule: background from `--bg`, color from `--text`, `max-width: 66ch`, `margin: 0 auto`, `padding: 1rem`, `line-height: 1.6`.
- An `h1, h2` rule with color from `--accent`.

In `index.html` and in `log.html`, add the link element inside head, under the title. Reload Firefox and click to Log: the same looks, from the same file.

Then give the site a dark mood. Under the body rule, add:

```text
@media (prefers-color-scheme: dark) {
  :root { --bg: #000000; --text: #cccccc; --accent: #62b086; }
}
```

Open the Inspector with `Ctrl+Shift+C`. Above its rules sit a sun and a moon: the buttons that switch the page between light and dark. Press each. Which rules did you have to touch to get a dark mood, and why does the seal get a lighter red?

```answer
style.css:

:root {
  --bg: #f5f5f5;
  --text: #252525;
  --accent: #478061;
}

body {
  background: var(--bg);
  color: var(--text);
  max-width: 66ch;
  margin: 0 auto;
  padding: 1rem;
  line-height: 1.6;
}

@media (prefers-color-scheme: dark) {
  :root { --bg: #000000; --text: #cccccc; --accent: #62b086; }
}

h1, h2 {
  color: var(--accent);
}

In the head of both pages, under the title:

  <link rel="stylesheet" href="style.css">

Only the custom properties change for the dark mood. Every rule that reads them follows on its own. The dark red would be too dim to read on dark paper, so the seal gets a lighter one.
```

## quiz
```quiz
q: Custom properties are set on `:root`. Which element does `:root` pick?
a: `html`, the page's root.
```

```quiz
q: Fill the gap: `color: ___(--accent);`
a: `var`
```

```quiz
q: Which element in head joins a page to its stylesheet?
a: `link`, with `rel="stylesheet"`.
```

## mistakes
- A missing semicolon between two declarations: the first swallows the second, and both are dropped. End every declaration with `;`.
- `var(seal)` without the two dashes: the name must match, `--accent`, dashes and all.
- `href="Style.css"` when the file is `style.css`: the page comes out plain, and nothing on it says why. Compare the href with the name `ls` shows, letter for letter.

## next
Next, flexbox, and your nav laid out in a row.
