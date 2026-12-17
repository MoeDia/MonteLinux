---
id: lua-tables-maps
title: Lua tables as maps
part: programming
order: 170
minutes: 20
needs: [lua-tables-lists]
---
## idea
A table can also hold a map: a key points to a value. `player.name` is the same as `player["name"]`. The dot is the short way, when the key is a plain word.

```term key
the name a value is stored under in a table, such as name in player.name
```

Assigning to a new key adds it. Assigning `nil` removes it. Reading a key that is not there gives `nil`, not an error.

`pairs` walks every key and value. The order is not promised, and it may change from run to run, so never rely on it. Lua stores each key in a hash: a number worked out from the key tells Lua where to look. That makes a lookup fast, and it is why the order is not kept.

```term pairs
a loop helper that walks every key and value of a table, in no promised order
```

The hash sign `#` counts list slots only. A table of names has no list slots, so `#` gives 0. To count keys, loop with `pairs` and add one each turn.

A value can be a table. Then dots chain: `game.hero.name`. Chain through a missing key and Lua stops with an error, because `nil` has no keys.

## example
The same kind of table, now with names for keys. Run `mkdir -p ~/code/lua && cd ~/code/lua`, then save this as `player.lua`:

```lua
local player = { name = "Ada", lives = 3 }
player.lives = player.lives - 1
player.level = 7
print(player.name, player.lives)
player.level = nil
for key, value in pairs({ a = 1 }) do
  print(key, value)
end
print(player.level)
local game = { hero = { name = "Ada" } }
print(game.hero.name)
```

Run `lua player.lua`:

```output
Ada	2
a	1
nil
Ada
```

## exercise
In `~/code/lua`, write `stock.lua`. Make `local stock = { apples = 3, pears = 5 }`. Add `plums = 2`. Remove `pears` by setting it to `nil`. Print `stock.apples`, `stock.plums` and `stock.pears`, one per line. Run `lua stock.lua`.

Then count the keys that are left: make a counter, loop with `pairs`, and print the counter.

```hint
Removing a key is an assignment: stock.pears = nil.
```

```answer
local stock = { apples = 3, pears = 5 }
stock.plums = 2
stock.pears = nil
print(stock.apples)
print(stock.plums)
print(stock.pears)

local n = 0
for key in pairs(stock) do
  n = n + 1
end
print(n)

It prints 3, 2, nil, then 2.
```

## quiz
```quiz
q: What does assigning nil to a key do?
a: It removes the key.
```
```quiz
q: What does reading a missing key give?
a: nil
```
```quiz
q: Is player.name the same as player["name"]?
a: Yes.
```
```quiz
q: What does player.pet.name do when player has no pet?
a: It stops with an error: attempt to index a nil value (field 'pet').
```

## mistakes
- Using `#` on a map: it counts list slots only, so a map of names gives 0. Count with a `pairs` loop.
- Chaining through a missing key: `player.pet.name` stops with an error. Check the middle first: `if player.pet then ... end`.
- Trusting the order of `pairs`: it can differ from run to run. When order matters, put the keys in a list and sort it with `table.sort`.

## next
Next: functions, which are values too, and closures.
