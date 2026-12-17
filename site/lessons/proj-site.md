---
id: proj-site
title: The site project and its licence
part: programming
order: 1400
minutes: 25
needs: [proj-bookshelf]
---
## idea
A licence is a file that says what others may do with your work. Without one, the law says: nothing.

```term copyright
the law that gives a work to its maker; nobody else may copy or change it without leave
```

You have copyright the moment you write a thing. You ask nobody and pay nothing.

```term licence
a file that says what others may do with a work, and on what terms
```

The file is named `LICENSE`, spelled the American way, so people and programs find it. Which text goes in? Never write your own: use a known one, whole.

```term MIT
the MIT License: anyone may use, change, share and sell the work, if its notice stays in each copy
```

The MIT text has three parts. The first gives leave: it starts with "Permission is hereby granted". The second sets one condition: the copyright line and the leave stay in every copy ("The above copyright notice"). The third promises nothing: if the work breaks, the maker is not to blame ("THE SOFTWARE IS PROVIDED").

The year and the name on the copyright line are yours to fill in. Every other word stays as it is. The official text is at [spdx.org/licenses/MIT.html](https://spdx.org/licenses/MIT.html).

Nothing runs a licence: it is read by people, and by programs that look for a file of that name.

## example
The start of a licence file, and its first lines read back:

```bash
printf 'MIT License\n\nCopyright (c) 2026 Ada\n\nPermission is hereby granted, free of charge\n' > LICENSE
head -n 3 LICENSE
grep -c 'free of charge' LICENSE
```
```output
MIT License

Copyright (c) 2026 Ada
1
```

## exercise
Press Super+Enter: a terminal opens. Make the project:

```bash
mkdir -p ~/code/projects/site && cd ~/code/projects/site
git init -b main
git config user.name "Ada"
git config user.email "ada@example.org"
```

The test first. Write `test_site.py` with nvim:

```python
page = open("index.html").read()

assert "<title>" in page
print("ok")
```

Add it and commit it as `add tests`. Copy the page you made in the HTML lessons with `cp ~/code/site/index.html .`. If you have none, write a short `index.html` with a `<title>` in nvim. Run `python3 test_site.py`: `ok`. Add `index.html` and commit it as `add code`. Write a `README.md` as in the bookshelf project: Run is `python3 -m http.server 8000`, Tests is `python3 test_site.py`. Commit it as `add README`.

Now the licence. Type `nvim LICENSE`, press Enter, then `i`, and type the MIT text from the answer below, word for word, or copy it from the official page in Firefox. Put the year and your own name on the copyright line. Save, then find the three parts. Add it and commit it as `add licence`.

Last, say it in your own words: what may a stranger do with your site now, what must they keep, and what did you not promise?

```answer
The full MIT License text, with your name in place of Ada:

MIT License

Copyright (c) 2026 Ada

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

git log --reverse --format=%s then shows: add tests, add code, add README, add licence.
If the test says No such file, you are not in ~/code/projects/site.

In your own words: copyright is yours from the start; with no licence nobody may copy or change the work; MIT lets anyone use, change, share and sell it; the copyright line and the leave stay in every copy; you promise nothing about how it works.
```

## quiz
```quiz
q: What does the law allow others to do with work that has no licence?
a: Nothing.
```
```quiz
q: What is the licence file called?
a: LICENSE
```
```quiz
q: Which licence lets anyone use, change, share and sell the work if its notice stays?
a: MIT
```

## mistakes
- No licence, because the project is small: then nobody may copy even one line of it. Add a `LICENSE` to anything you share.
- A licence in your own words: no one knows what it allows, so no one dares to use the work. Use a known text, whole.
- Somebody else's picture or font in your project: your licence covers your own work only. Keep their licence with it, or leave it out.

## next
Next: the habit tracker and its `.gitignore`.
