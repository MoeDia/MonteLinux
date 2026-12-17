# Lesson format

One Markdown file per lesson in `site/lessons/`, named `<id>.md`. `tools/build-site.py` turns them into the offline site in `rootfs/usr/local/share/learn/`.

## Header
```
---
id: services-runit            # lower case, digits and -; equals the file name
title: Services start and stop with runit
part: system                  # system | programming | agents | projects | typing | chess
order: 120                    # position inside the part (gaps of 10)
minutes: 12                   # honest reading + doing time
needs: [what-void-is]         # ids that must come first (may be empty)
---
```

## Sections, in this order
1. `## idea` — what it is and why, in plain words. 120–300 words.
2. `## example` — one worked example the reader can type, with what they will see.
3. `## exercise` — one task. Its answer follows in an ` ```answer ` block, hidden until revealed.
4. `## quiz` — 2–4 ` ```quiz ` blocks, each `q:` then `a:`, answers hidden until revealed.
5. `## mistakes` — 2–4 common mistakes as a list: what people do, what happens, what to do instead.
6. `## next` — one sentence pointing to what comes next.

## Blocks
- ` ```bash `, ` ```python `, ` ```lua `, ` ```c `, ` ```rust `, ` ```sql `, ` ```html `, ` ```text ` — code, shown as a terminal window.
- ` ```keys ` — one key or command per line, then spaces, then what happens.
- ` ```output ` — what the screen shows.
- ` ```term <word> ` — a definition of `<word>`, one paragraph.
- ` ```hint ` — a hint, hidden until revealed.
- ` ```answer ` and ` ```quiz ` — hidden until revealed.
- Inline: `code`, **bold** (sparingly), [links](https://…) only to official documentation.

## Rules
- Everything matches this system: Void Linux, runit, xbps, Sway, foot, bash, the apps and keys in `docs/decisions.md`. No other distribution, init system or package manager.
- No names of earlier projects, people, the course's history, or this repo. No "we", "our system": it is "this PC" or "Void".
- Plain English, short sentences, second person. No filler, no jokes that age.
- Nothing grades the reader: no automatic checks, no scores.
- Commands must be correct for Void as of December 2026; when unsure, say what to check (`man`, `--help`).
