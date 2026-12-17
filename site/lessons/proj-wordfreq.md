---
id: proj-wordfreq
title: Project: the word counter
part: programming
order: 700
minutes: 20
needs: [lua-modules-require]
---
## idea
Nothing new today. You build one small program from the Lua you have learnt: a string, a table used as a map, a function, and a module.

The program counts how often each word occurs in a sentence and prints the words, the most frequent first.

Four ideas work together. A string method, `gmatch("%a+")`, cuts the text into words. A table keyed by word is a map, and a missing key gives `nil`, so `(counts[w] or 0) + 1` starts each count at 0. A function passed to `table.sort` says which of two names comes first. The module keeps counting apart from printing, so another file can count a different text with the same function.

Build it in three pieces and run after each one:

- The module `words.lua`: a function `M.count(text)` that returns a table of word to number. Words are made lower case first, so `The` and `the` count together.
- The sorting: `pairs` gives the names in no fixed order, so collect them into a list, then `table.sort` them by count, and by name when the counts are equal.
- The main file `main.lua`: require the module, count one sentence, print one line for each word.

## example
A string method finds each word, and a table counts them by name. Try it straight from the prompt:

```bash
mkdir -p ~/code/lua && cd ~/code/lua
lua -e 'local counts = {}
for w in ("the cat the hat"):gmatch("%a+") do
  counts[w] = (counts[w] or 0) + 1
end
print(counts.the, counts.cat, counts.dog)'
```

```output
2	1	nil
```

## exercise
In `~/code/lua`, build the word counter in its three pieces.

Piece 1: write `words.lua`. It starts with `local M = {}`, defines `function M.count(text)`, which makes `local counts = {}`, loops with `for w in text:lower():gmatch("%a+") do`, adds one to `counts[w]`, and returns `counts`. The file ends with `return M`.

Pieces 2 and 3: write `main.lua`. Require the module, count the sentence `"the cat and the hat and the bat"`, collect the names into a list, sort it (higher count first, then by name), and print each name with its count. Run `lua main.lua`.

Then predict: if the sentence ends with `The`, how does the first line change?

```hint
Inside the sort function: if counts[a] ~= counts[b] then return counts[a] > counts[b] end, and after that return a < b.
```

```answer
words.lua:

local M = {}
function M.count(text)
  local counts = {}
  for w in text:lower():gmatch("%a+") do
    counts[w] = (counts[w] or 0) + 1
  end
  return counts
end
return M

main.lua:

local words = require("words")
local counts = words.count("the cat and the hat and the bat")
local names = {}
for name in pairs(counts) do
  names[#names + 1] = name
end
table.sort(names, function(a, b)
  if counts[a] ~= counts[b] then
    return counts[a] > counts[b]
  end
  return a < b
end)
for _, name in ipairs(names) do
  print(name, counts[name])
end

lua main.lua prints (a tab between name and number):
the   3
and   2
bat   1
cat   1
hat   1

With "The" added at the end, the first line becomes "the 4", because lower() turns The into the.
```

## quiz
```quiz
q: Which string method gives each word in turn?
a: gmatch
```
```quiz
q: What does counts[w] or 0 give for a word not yet counted?
a: 0
```
```quiz
q: What does the function given to table.sort return?
a: true when its first argument should come before its second.
```

## mistakes
- Sorting the map itself: `table.sort` works only on a list numbered 1, 2, 3, so nothing useful happens to a table keyed by words. Collect the keys into a list and sort that.
- Forgetting `lower()`: `The` and `the` are counted as two different words. Lower the text before you split it.
- Writing `counts[w] + 1` with no `or 0`: the first time, `counts[w]` is `nil`, and Lua stops with "attempt to perform arithmetic on a nil value". Write `(counts[w] or 0) + 1`.

## next
Next: errors, and how `pcall` catches them.
