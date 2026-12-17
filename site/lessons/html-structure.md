---
id: html-structure
title: The parts of a page
part: programming
order: 980
minutes: 20
needs: [html-first-page]
---
## idea
Five elements name the big parts of a page. They draw nothing. They say what each part is for, the way `h1` and `p` do for smaller parts.

- `<header>` is the top: the site's name, often the nav.
- `<nav>` holds the main ways around the site.
- `<main>` is what this page is about. A page has one.
- `<article>` is a piece that stands on its own: a post, one day of a log.
- `<footer>` is the end: who made it, when.

```term landmark
a big named part of a page (header, nav, main, footer) that a screen reader can jump to.
```

```term article
an element for a piece that would still make sense alone, copied to another site.
```

`<h2>` is the heading one step under `h1`: the title of a part. A page has one `h1` and as many `h2` as it has parts.

A browser turns these parts into landmarks. A screen reader lists them, and its user jumps straight to main or to the nav. A sighted reader does the same with the eye: the top, the middle, the end. A plain `<div>` is a box with no meaning; nobody can jump to it. Use it only when no named part fits.

## example
A page cut into named parts:

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My shelf</title>
</head>
<body>
  <header>
    <h1>My shelf</h1>
    <nav><a href="books.html">Books</a> <a href="notes.html">Notes</a></nav>
  </header>
  <main>
    <article>
      <h2>The C Programming Language</h2>
      <p>Read slowly, one exercise a night.</p>
    </article>
  </main>
  <footer>
    <p>Written by hand.</p>
  </footer>
</body>
</html>
```

In Firefox the page looks almost the same as before: the five new tags draw nothing.

```output
My shelf

Books Notes

The C Programming Language

Read slowly, one exercise a night.

Written by hand.
```

To count the elements of a page, how many times each tag opens:

```bash
grep -o '<[a-z][a-z0-9]*' index.html | sort | uniq -c
```

## exercise
In `~/code/web`, open `index.html`. Give it its parts:

- Put `<header>` above the `h1` and `</header>` below it.
- Inside the header, under the `h1`, add `<nav><a href="index.html">Home</a></nav>`. Copy the link as it stands: links come in the next lesson.
- Wrap both paragraphs in `<main>` and `</main>`.
- Inside main, under them, add an article with `<h2>Day 1</h2>` and `<p>My page has its parts now: header, nav, main and footer.</p>`.
- After main, add a footer holding `<p>Made by hand in Neovim.</p>`.

Before you reload Firefox, guess: does anything new show for the header itself?

Then a bug: a friend's log has three articles, and each sits inside its own `<main>`. How many mains does their page have, and how many may it have?

```hint
The five parts are names, not looks.
```

```answer
Nothing new shows for header, main or footer themselves: they are names, not looks. Only the new words show.

index.html:

<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My site</title>
</head>
<body>
  <header>
    <h1>My site</h1>
    <nav><a href="index.html">Home</a></nav>
  </header>
  <main>
    <p>I learn to code here, <em>one small step</em> a day.</p>
    <p>This site is my record: what I build, as I build it.</p>
    <article>
      <h2>Day 1</h2>
      <p>My page has its parts now: header, nav, main and footer.</p>
    </article>
  </main>
  <footer>
    <p>Made by hand in Neovim.</p>
  </footer>
</body>
</html>

The friend's page has three mains and may have one. One main should hold all three articles, since together they are what the page is about.
```

## quiz
```quiz
q: Which element holds the main ways around the site?
a: `nav`
```

```quiz
q: Which element holds who made the page, at its end?
a: `footer`
```

```quiz
q: Which element holds a piece that stands on its own, like one day of a log?
a: `article`
```

## mistakes
- Two main elements on one page: the standard allows one shown main. Put every article inside the one main.
- main inside an article or a header: main is the page's middle, never a part of a part.
- A `<div>` where a part has a name: nobody can jump to it. Use header, nav, main, article or footer when one fits.

## next
Next, links between your pages, and a picture that says what it shows.
