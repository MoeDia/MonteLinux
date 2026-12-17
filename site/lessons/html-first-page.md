---
id: html-first-page
title: A first page, by hand
part: programming
order: 970
minutes: 20
needs: [nvim-moves]
---
## idea
HTML is plain text with tags. A tag is a word in angle brackets. Most come in pairs: `<p>` opens a paragraph and `</p>` closes it. Whatever is between them is the paragraph.

```term HTML
the language web pages are written in: plain text, with tags that say what each part is.
```

```term tag
a word in angle brackets, like `<p>`; most come in pairs, like `<p>` and `</p>`.
```

```term element
a tag pair and what is inside it: one part of the page.
```

Each tag says what a part is, not how it looks. `<h1>` is the page's main heading, `<p>` a paragraph, and `<em>` is a stress in your voice. The browser picks the looks for now; soon you choose them yourself. Screen readers and search engines read the same tags, so the right element helps them too.

```term semantic HTML
picking each element for what the part is (a heading, a paragraph), not for how it looks.
```

The frame is the same on every page. `<!doctype html>` says the file is modern HTML. `<html lang="en">` wraps everything and names the language. `<head>` holds facts about the page: `<meta charset="utf-8">` lets any letter show right, and `<title>` names the browser tab. `<body>` holds what you see.

The browser does not show your text as it stands. It reads the tags and builds a tree of elements, the DOM, then draws that tree. On the page, a run of spaces and new lines counts as one space, so the indents are only for you.

```term DOM
the tree of elements a browser builds from the HTML, before it draws anything.
```

## example
Open a terminal with `Super+Return`. Make a folder for your site and a first page:

```bash
mkdir -p ~/code/web && cd ~/code/web
nvim index.html
```

Press `i` and type this page by hand, not pasted: your fingers learn the frame. Then press Esc, type `:wq` and press Enter.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My site</title>
</head>
<body>
  <h1>My site</h1>
  <p>I learn to code here, <em>one small step</em> a day.</p>
</body>
</html>
```

Open it in Firefox. It opens in a new tab; if Firefox was closed, this terminal stays busy until you close it, so use a second terminal for the next commands.

```bash
firefox index.html
```

The tab says "My site". The page shows a big heading and one paragraph, with "one small step" in italics:

```output
My site

I learn to code here, one small step a day.
```

Press `Ctrl+Shift+C` in Firefox: the Inspector opens and shows the tree. Click a word on the page and its element lights up in the tree.

## exercise
Add a second paragraph under the first: `<p>This site is my record: what I build, as I build it.</p>`. Save, reload Firefox with `Ctrl+R`, and look.

Before you reload, guess: which words show on the page, and which show only on the tab?

Then find a bug. A friend's page shows everything after one line in italics. Their line is `<p>One <em>small step a day.</p>`. What is missing? Try the broken line in your page, reload, look, and put it right again.

```hint
The tab shows the title. The page shows only what is inside body.
```

```answer
The tab shows "My site", from title. The page shows the h1 and both paragraphs, from body.

index.html:

<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My site</title>
</head>
<body>
  <h1>My site</h1>
  <p>I learn to code here, <em>one small step</em> a day.</p>
  <p>This site is my record: what I build, as I build it.</p>
</body>
</html>

The bug: the line has no </em>. Without it the browser keeps the stress going, into every paragraph after it. Every <em> needs its </em>.
```

## quiz
```quiz
q: Which element holds everything a visitor sees on the page?
a: `body`
```

```quiz
q: Which element names the browser tab?
a: `title`, inside `head`.
```

```quiz
q: Which element is the page's main heading?
a: `h1`
```

## mistakes
- A closing tag without its slash: `<p>` where `</p>` belongs opens a second paragraph. Check that every closing tag starts with `</`.
- Text outside body: browsers move it into body anyway, so the tree is not what you wrote. Keep everything you show between `<body>` and `</body>`.
- `<b>` or `<i>` for meaning: say it with `<strong>` (important) or `<em>` (stressed) instead.

## next
Next, header, nav, main, article and footer: the parts every page of your site shares.
