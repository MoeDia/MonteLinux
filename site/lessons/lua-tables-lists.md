---
id: lua-tables-lists
title: Lua tables as lists
part: programming
order: 660
minutes: 20
needs: [lua-strings]
---
## idea
A table is Lua's one container. Curly braces make it. Used as a list, it counts from 1, not from 0: `books[1]` is the first item, and `books[0]` is `nil`.

```term Lua table
Lua's one container, made with curly braces; it holds a list, a map, or both
```

A hash before a table gives how many items it holds: `#books`. `table.insert(books, item)` adds an item at the end. `table.remove(books)` takes the last one out and returns it; `table.remove(books, 1)` takes the first, and the rest move down by one.

`ipairs` walks the list in order and stops at the first `nil`. Each turn it gives two things: the position and the item.

```term ipairs
a loop helper that walks a table's items 1, 2, 3 in order and stops at the first nil
```

A name holds only a link to the table. So `local b = a` does not copy anything: both names point to one table, and a change through one shows in the other.

Keep a list free of holes. A `nil` in the middle makes the hash unsure where the list ends, and `ipairs` stops at the hole.

## example
A list of three books, and what you can do with it. Run `mkdir -p ~/code/lua && cd ~/code/lua`, then save this as `books.lua`:

```lua
local books = { "Middlemarch", "Emma", "Ulysses" }
print(books[1])
print(#books)
table.insert(books, "Hamlet")
for i, title in ipairs(books) do
  print(i, title)
end
```

Run `lua books.lua`:

```output
Middlemarch
3
1	Middlemarch
2	Emma
3	Ulysses
4	Hamlet
```

## exercise
In `~/code/lua`, write `list.lua`. Make `local shelf = { "Middlemarch", "Emma" }`. Add `"Ulysses"` with `table.insert`. Walk it with `ipairs` and print each position, a space and the title with `string.format("%d %s", i, title)`. Run `lua list.lua`.

Before you run it, predict what this prints, then try it in a second file:

```lua
local a = { "x", "y" }
local b = a
table.insert(b, "z")
print(#a, a[0])
```

```hint
Name both things ipairs gives in the for line: for i, title in ipairs(shelf) do
```

```answer
local shelf = { "Middlemarch", "Emma" }
table.insert(shelf, "Ulysses")
for i, title in ipairs(shelf) do
  print(string.format("%d %s", i, title))
end

It prints:
1 Middlemarch
2 Emma
3 Ulysses

The second file prints "3  nil" (with a tab between). b and a are one table, so inserting through b changes a, and a list has nothing at position 0.
```

## quiz
```quiz
q: What is the first index of a Lua list?
a: 1
```
```quiz
q: Which call adds an item at the end?
a: table.insert(list, item)
```
```quiz
q: What does ipairs give on each turn?
a: The position and the item.
```

## mistakes
- Counting from 0: `books[0]` is `nil`, and the first book is skipped. The first item is `books[1]`.
- Copying with `b = a`: both names are one table, so changing one changes the other. Build a new table and insert the items if you need a real copy.
- Leaving a `nil` in a list: `#` and `ipairs` may stop early. Remove items with `table.remove`, which closes the gap.

## next
Next: tables as maps, where the keys are names instead of numbers.
