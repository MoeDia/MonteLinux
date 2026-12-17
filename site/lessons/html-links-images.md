---
id: html-links-images
title: Links and pictures
part: programming
order: 410
minutes: 25
needs: [html-structure]
---
## idea
`<a>` makes a link. Its words are what you click; its `href` says where it goes. `href="index.html"` is a file beside this page. `href="https://html.spec.whatwg.org/"` is a page out on the web.

```term attribute
a name and a value inside an opening tag, like `href="index.html"`: a fact about that element.
```

```term relative URL
a link like `log.html` that starts from the folder of this page, so the site still works when moved.
```

`<img>` shows a picture. It has no closing tag: it holds no text, only attributes. `src` is the file. `alt` is the picture said in words, for anyone who cannot see it. `width` and `height` are its size in pixels, so the page keeps its place free before the picture arrives and the text does not jump.

Without alt, a screen reader can only guess from the file name.

A relative URL is read from the page's own folder. `log.html` beside `index.html` works on this PC and on any server. A link to a full path like `/home/you/code/web/log.html` works on this PC only.

```term SVG
a picture written as text: shapes with sizes and colours, sharp at any size.
```

Here is one: an 8 by 8 square in red with a thin pale square inside, shown 64 pixels wide. Call it your seal.

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8" width="64" height="64">
  <rect width="8" height="8" fill="#478061"/>
  <rect x="1" y="1" width="6" height="6" fill="none" stroke="#f5f5f5" stroke-width="0.5"/>
</svg>
```

## example
Two links and two pictures, one with alt and one without:

```html
<p>Back <a href="index.html">home</a>, or read
<a href="https://html.spec.whatwg.org/">the HTML standard</a>.</p>
<p><img src="wave.png" alt="Hokusai's Great Wave, in blue" width="96" height="64"></p>
<p><img src="fuji.png" width="96" height="64"></p>
```

If the picture files are missing, Firefox shows the first one's alt words in its place, and only an empty box for the second:

```output
Back home, or read the HTML standard.

Hokusai's Great Wave, in blue

[ ]
```

## exercise
In `~/code/web`, make your seal and a second page.

- Write the seal from the idea into `seal.svg`, by hand. Open it with `firefox seal.svg`: a red seal.
- In `index.html`, put `<img src="seal.svg" alt="My red seal" width="64" height="64">` in the header, above the `h1`.
- In the nav, after Home's `</a>`, type one space and `<a href="log.html">Log</a>`.
- Copy the page: `cp index.html log.html`. In `log.html`, change the title to `Log` and delete the two paragraphs, keeping the article. Under it, still inside main, add a second article: `<h2>Day 2</h2>` and `<p>Two pages now, linked both ways, and a seal in SVG.</p>`.
- In `index.html`, delete the article.

Open `index.html` in Firefox and click both ways. Then rename `seal.svg` to `seal-old.svg` for a moment and reload: what shows where the seal was? Rename it back.

Last, a bug: a friend's link says `href="Log.html"` and their file is `log.html`. It worked on their old laptop; here it shows "not found". Why?

```hint
Linux tells capital letters apart in file names.
```

```answer
seal.svg:

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8" width="64" height="64">
  <rect width="8" height="8" fill="#478061"/>
  <rect x="1" y="1" width="6" height="6" fill="none" stroke="#f5f5f5" stroke-width="0.5"/>
</svg>

In both pages the header is now:

  <header>
    <img src="seal.svg" alt="My red seal" width="64" height="64">
    <h1>My site</h1>
    <nav><a href="index.html">Home</a> <a href="log.html">Log</a></nav>
  </header>

log.html has the title Log, and in main the two articles, Day 1 and Day 2. index.html keeps its two paragraphs and no article.

With the seal renamed, Firefox shows the alt words "My red seal" in a 64 by 64 box.

The bug: Log.html and log.html are two different names on Linux. Some systems ignore case, so the link worked there. Write links in the same case as the files.
```

## quiz
```quiz
q: Which attribute says where a link goes?
a: `href`
```

```quiz
q: Which attribute of img says the picture in words?
a: `alt`
```

```quiz
q: Does img have a closing tag?
a: No. It holds no text, only attributes.
```

## mistakes
- A space in a file name: `my log.html` becomes `my%20log.html` in every address. Use `my-log.html`.
- alt that repeats the file name, like `alt="seal.svg"`. Say what the picture shows.
- A link to a full path like `/home/you/code/web/log.html`. It breaks the day the site leaves this PC; use `log.html`.

## next
Next, your first stylesheet, with your colours named once.
