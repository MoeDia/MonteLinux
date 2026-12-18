#!/usr/bin/env python3
"""Build the offline learning site from site/ into rootfs/usr/local/share/learn/.

Lessons are Markdown files in the format of docs/lesson-format.md. Standard library only.
  build-site.py          build
  build-site.py --check  build into a temporary folder and fail if the committed site differs
"""
import filecmp
import html
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site"
OUT = ROOT / "rootfs/usr/local/share/learn"
PIECES = ROOT / "docs/design/assets/chess"
PARTS = [("system", "Linux and this system"), ("programming", "Programming"), ("agents", "Agents"),
         ("projects", "Projects"), ("typing", "Typing"), ("chess", "Chess")]
SECTIONS = ["idea", "example", "exercise", "quiz", "mistakes", "next"]
HIDDEN = {"answer": "show answer", "hint": "show hint"}


class LessonError(Exception):
    pass


def inline(text: str) -> str:
    """Inline Markdown: `code`, **bold**, [text](https://url). Everything else is escaped."""
    out, pos = [], 0
    for m in re.finditer(r"`([^`]+)`|\*\*([^*]+)\*\*|\[([^\]]+)\]\((https?://[^)\s]+)\)", text):
        out.append(html.escape(text[pos:m.start()]))
        if m.group(1) is not None:
            out.append(f"<code>{html.escape(m.group(1))}</code>")
        elif m.group(2) is not None:
            out.append(f"<strong>{html.escape(m.group(2))}</strong>")
        else:
            out.append(f'<a href="{html.escape(m.group(4))}">{html.escape(m.group(3))}</a>')
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)


def block(kind: str, arg: str, body: str) -> str:
    """One fenced block."""
    esc = html.escape(body.rstrip("\n"))
    if kind == "quiz":
        q = re.search(r"^q:\s*(.*)$", body, re.M)
        a = re.search(r"^a:\s*(.*(?:\n(?!q:).*)*)", body, re.M)
        if not q or not a:
            raise LessonError("quiz block needs q: and a:")
        return (f'<div class="quiz"><p>{inline(q.group(1))}</p>'
                f'<details><summary>show answer</summary><p>{inline(a.group(1).strip())}</p></details></div>')
    if kind in HIDDEN:
        return f'<details class="{kind}"><summary>{HIDDEN[kind]}</summary><pre>{esc}</pre></details>'
    if kind == "term":
        return f'<p class="term"><dfn>{html.escape(arg)}</dfn> {inline(body.strip())}</p>'
    if kind == "keys":
        rows = []
        for line in body.rstrip("\n").splitlines():
            key, *what = re.split(r"\s{2,}", line.strip(), maxsplit=1)
            rows.append(f"<tr><td><kbd>{html.escape(key)}</kbd></td><td>{inline(what[0] if what else '')}</td></tr>")
        return f'<table class="keys">{"".join(rows)}</table>'
    label = kind or "text"
    return f'<figure class="code"><figcaption>{html.escape(label)}</figcaption><pre>{esc}</pre></figure>'


def markdown(md: str) -> str:
    """The Markdown subset lessons use: ## headings, paragraphs, - lists, fenced blocks."""
    out, para, items, kind = [], [], [], ["ul"]

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if items:
            out.append(f"<{kind[0]}>" + "".join(f"<li>{inline(i)}</li>" for i in items) + f"</{kind[0]}>")
            items.clear()

    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        fence = re.match(r"^```(\w*)\s*(.*)$", line)
        if fence:
            flush()
            body = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i])
                i += 1
            if i == len(lines):
                raise LessonError("unclosed ``` block")
            out.append(block(fence.group(1), fence.group(2), "\n".join(body) + "\n"))
        elif line.startswith("## "):
            flush()
            name = line[3:].strip()
            out.append(f'<h2 id="{html.escape(name)}">{html.escape(name)}</h2>')
        elif re.match(r"^\s*([-*]|\d+\.) ", line):
            ordered = "ol" if re.match(r"^\s*\d+\.", line) else "ul"
            if para or (items and kind[0] != ordered):
                flush()
            kind[0] = ordered
            items.append(re.sub(r"^\s*([-*]|\d+\.) ", "", line))
        elif not line.strip():
            flush()
        elif items and line.startswith("  "):
            items[-1] += " " + line.strip()
        else:
            para.append(line.strip())
        i += 1
    flush()
    return "\n".join(out)


def read_lesson(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise LessonError("missing --- header")
    meta = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        value = re.sub(r"\s+#.*$", "", value).strip()
        meta[key.strip()] = value
    needs = meta.get("needs", "[]").strip("[]")
    lesson = {
        "id": meta.get("id", ""), "title": meta.get("title", ""), "part": meta.get("part", ""),
        "order": int(meta.get("order", "0") or 0), "minutes": int(meta.get("minutes", "0") or 0),
        "needs": [n.strip() for n in needs.split(",") if n.strip()], "body": m.group(2),
    }
    if lesson["id"] != path.stem:
        raise LessonError(f"id '{lesson['id']}' differs from the file name")
    if lesson["part"] not in dict(PARTS):
        raise LessonError(f"unknown part '{lesson['part']}'")
    prose = re.sub(r"^```.*?^```", "", lesson["body"], flags=re.M | re.S)   # headings inside code are code
    found = re.findall(r"^## (\w+)", prose, re.M)
    if found != SECTIONS:
        raise LessonError(f"sections {found} must be {SECTIONS}")
    return lesson


def sequence(lessons: dict) -> list:
    """Order inside each part by `order`, each lesson preceded by whatever it needs (recursively)."""
    ordered, placed = [], set()

    def visit(lesson, path):
        if lesson["id"] in placed:
            return
        if lesson["id"] in path:
            raise LessonError("circular needs: " + " -> ".join(path + [lesson["id"]]))
        for n in sorted((lessons[n] for n in lesson["needs"] if n in lessons and lessons[n]["part"] == lesson["part"]),
                        key=lambda l: (l["order"], l["id"])):
            visit(n, path + [lesson["id"]])
        placed.add(lesson["id"])
        ordered.append(lesson)

    for part, _ in PARTS:
        for lesson in sorted((l for l in lessons.values() if l["part"] == part), key=lambda l: (l["order"], l["id"])):
            visit(lesson, [])
    return ordered


def page(title: str, body: str, depth: int, total: int, script: str = "") -> str:
    up = "../" * depth
    tail = f'<script src="{up}assets/{script}"></script>' if script else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{html.escape(title)}</title><link rel="stylesheet" href="{up}assets/style.css"></head>
<body data-root="{up}">
<header class="bar"><a class="days" href="{up}index.html" data-total="{total}">{total} days</a></header>
{body}
<script src="{up}assets/app.js"></script>{tail}
</body></html>
"""


def nav(ordered: list, part: str, current: str, depth: int) -> str:
    up = "../" * depth
    rows = "".join(
        f'<li><a href="{up}lessons/{l["id"]}.html"{" class=here" if l["id"] == current else ""} data-id="{l["id"]}">{html.escape(l["title"])}</a></li>'
        for l in ordered if l["part"] == part)
    return f'<nav class="list"><h3>{html.escape(dict(PARTS)[part])}</h3><ol>{rows}</ol></nav>'


def build(out: Path) -> int:
    if out.exists():
        shutil.rmtree(out)
    (out / "lessons").mkdir(parents=True)
    lessons, errors = {}, []
    for path in sorted((SRC / "lessons").glob("*.md")):
        try:
            lesson = read_lesson(path)
            lesson["html"] = markdown(lesson["body"])
            lessons[lesson["id"]] = lesson
        except LessonError as e:
            errors.append(f"{path.name}: {e}")
    for l in lessons.values():
        for n in l["needs"]:
            if n not in lessons:
                errors.append(f"{l['id']}.md: needs unknown lesson '{n}'")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    ordered = sequence(lessons)
    for i, l in enumerate(ordered):
        same = [x for x in ordered if x["part"] == l["part"]]
        k = same.index(l)
        nxt = same[k + 1] if k + 1 < len(same) else None
        outline = "".join(f'<li><a href="#{s}">{s}</a></li>' for s in SECTIONS)
        body = (f'<main class="lesson">{nav(ordered, l["part"], l["id"], 1)}'
                f'<article><p class="label">{html.escape(dict(PARTS)[l["part"]])} · {l["minutes"]} min</p>'
                f'<h1>{html.escape(l["title"])}</h1>{l["html"]}'
                f'<div class="review" data-id="{l["id"]}"><button data-had="1">Had it <kbd>1</kbd></button>'
                f'<button data-had="0">Missed it <kbd>2</kbd></button></div>'
                + (f'<p class="next"><a href="{nxt["id"]}.html">{html.escape(nxt["title"])}</a></p>' if nxt else "")
                + f'</article><nav class="outline"><h3>On this page</h3><ol>{outline}</ol></nav></main>')
        (out / "lessons" / f'{l["id"]}.html').write_text(page(l["title"], body, 1, len(ordered)), encoding="utf-8")
    index = [{k: l[k] for k in ("id", "title", "part", "minutes")} for l in ordered]
    parts = "".join(f'<section><h3>{html.escape(name)}</h3><ol class="list">'
                    + "".join(f'<li><a href="lessons/{l["id"]}.html" data-id="{l["id"]}">{html.escape(l["title"])}</a></li>'
                              for l in ordered if l["part"] == key)
                    + "</ol></section>" for key, name in PARTS if any(l["part"] == key for l in ordered))
    home = (f'<main class="home"><article><h1>Today</h1><div id="today"></div>'
            f'<p class="links"><a href="typing.html">Typing</a> · <a href="chess.html">Chess</a></p>'
            f'<div class="course">{parts}</div></article></main>'
            f'<script>window.LESSONS={json.dumps(index, separators=(",", ":"))};</script>')
    (out / "index.html").write_text(page("learn", home, 0, len(ordered)), encoding="utf-8")
    (out / "typing.html").write_text(page("Typing", '<main class="typing"><nav class="list" id="stages"></nav><section id="trainer"></section></main><script src="typing/stages.js"></script>', 0, len(ordered), "typing.js"), encoding="utf-8")
    (out / "chess.html").write_text(page("Chess", '<main class="chess"><nav class="list" id="puzzles"></nav><section id="board"></section><aside id="panel"></aside></main><script src="chess/puzzles.js"></script><script src="assets/chess-rules.js"></script>', 0, len(ordered), "chess.js"), encoding="utf-8")
    shutil.copytree(SRC / "assets", out / "assets")
    # data as scripts: Firefox does not let file:// pages fetch() local files
    for data, name in (("typing/stages.json", "STAGES"), ("chess/puzzles.json", "PUZZLES")):
        src = SRC / data
        if src.exists():
            (out / data).parent.mkdir(parents=True, exist_ok=True)
            payload = json.dumps(json.loads(src.read_text(encoding="utf-8")), separators=(",", ":"))
            (out / data).with_suffix(".js").write_text(f"window.{name}={payload};\n", encoding="utf-8")
    if (SRC / "chess/engine").exists():
        shutil.copytree(SRC / "chess/engine", out / "chess/engine")
    if PIECES.exists():
        shutil.copytree(PIECES, out / "chess" / "pieces")
    print(f"{len(ordered)} lessons")
    return 0


def same_tree(a: Path, b: Path) -> bool:
    cmp = filecmp.dircmp(a, b)
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return False
    return all(same_tree(a / d, b / d) for d in cmp.common_dirs)


def main() -> int:
    if "--check" in sys.argv:
        with tempfile.TemporaryDirectory() as tmp:
            if build(Path(tmp) / "learn"):
                return 1
            if not OUT.exists() or not same_tree(Path(tmp) / "learn", OUT):
                print("the built site differs from rootfs/usr/local/share/learn: run tools/build-site.py", file=sys.stderr)
                return 1
        return 0
    return build(OUT)


if __name__ == "__main__":
    sys.exit(main())
