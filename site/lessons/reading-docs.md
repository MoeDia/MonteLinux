---
id: reading-docs
title: Reading documentation without fear
part: programming
order: 540
minutes: 15
needs: [security-basics-2]
---
## idea
Documentation is made to be searched, not read from the top. Read the first lines, then jump to the one word you need.

```term synopsis
the usage lines at the top of a help or man page: every way the command can be written
```

Its grammar is small. Square brackets hold what you may leave out. A bar `|` between options means one of them, never two. A word in capitals, such as INDENT, is a value you supply. In the example below, everything is optional, and `--indent`, `--tab`, `--no-indent` and `--compact` exclude each other.

Below the synopsis comes the list of options, one or two lines each. Do not read it: search it. Think of a word the line must contain, such as sort or space, and let grep find it: `--help | grep WORD`. When the text sits on the line under the option, `grep -B 1` shows one line before each match too.

`man NAME` opens the full manual page in a pager. Inside it, `/word` and Enter jumps to a word, n to the next match, q leaves.

Python documents itself the same way. `python3 -m pydoc NAME` shows the page for NAME, such as str.split. Near the top it shows the signature.

```term signature
a function's name and parameters, each default after =: split(self, /, sep=None, maxsplit=-1)
```

A `/` means the parameters before it are given by position only, never by name.

Trust the help of the version on this PC over a forum answer: options change between versions.

## example
The first lines of a tool's help: the whole grammar of the command, before a single option is explained.

```bash
python3 -m json.tool --help | head -n 4
```
```output
usage: python3 -m json.tool [-h] [--sort-keys] [--no-ensure-ascii]
                            [--json-lines] [--indent INDENT | --tab |
                            --no-indent | --compact]
                            [infile] [outfile]
```

Your first line may say python3 with its version number, such as python3.14; the options are the same.

## exercise
You want a JSON file printed with its keys in order and no spaces at all. Find the options in the help alone.

Press Super+Enter: a terminal opens. Type `mkdir -p ~/code/docs && cd ~/code/docs` and press Enter. Type `printf '{"b": 1, "a": 2}\n' > a.json` and press Enter.

First predict from the example: can `--indent 2` and `--compact` go in one command? Try `python3 -m json.tool --indent 2 --compact a.json` and read the last line.

Now search: `python3 -m json.tool --help | grep sort`, then `python3 -m json.tool --help | grep space`. Run the command with the two options you found. Then open `python3 -m pydoc str.split`, find what maxsplit is when you leave it out, and press q.

Last: which option of sort orders sizes like 2K and 1G correctly? Use only `sort --help` and grep.

```hint
Such sizes are called human-readable. In GNU sort's help, the option and its text sit on two lines.
```

```answer
--indent 2 and --compact together: python3 refuses with argument --compact: not allowed with argument --indent. The bar in the synopsis said so.

grep sort shows the usage line and --sort-keys. grep space shows three lines; the last is --compact, suppress all whitespace separation.

python3 -m json.tool --sort-keys --compact a.json prints {"a":2,"b":1}

The pydoc page shows split(self, /, sep=None, maxsplit=-1): maxsplit is -1, no limit.

sort --help | grep -B 1 human shows -h, --human-numeric-sort and, under it, compare human readable numbers (e.g., 2K 1G). du -h . | sort -h lists sizes in order.
```

## quiz
```quiz
q: In a synopsis, what does the bar | between two options mean?
a: One of them, never both.
```
```quiz
q: Which command shows Python's own page for str.split?
a: python3 -m pydoc str.split
```
```quiz
q: Which grep option shows one line before each match?
a: -B 1
```

## mistakes
- Reading the whole page from the top: you tire before the answer. Search for the word instead.
- Two options from one `[ a | b ]` group: the tool refuses them. Pick one.
- Trusting a forum answer over the `--help` of the version you have: options change between versions. Check the help on this PC.

## next
Next: bash variables, names for values, and the quotes that keep them whole.
