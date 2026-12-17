---
id: chess-endgame-basics
title: Endgame basics: opposition and key squares
part: chess
order: 100
minutes: 25
needs: [chess-pawn-structure]
---

## idea

With few pieces left, the king becomes a fighting piece. The simplest endgame, king and one pawn against a king, teaches two ideas you will use in every endgame.

**The opposition.** Two kings stand in opposition when they face each other on the same file (or rank) with exactly one square between them. Neither may step onto the squares between, so whoever has to move must give way. The side that is *not* to move "has the opposition". In king and pawn endings, the side with the opposition often decides the result.

**Key squares.** For each pawn there are squares where, if the attacking king reaches one, the pawn promotes whatever the defender does. For a pawn on its 2nd, 3rd or 4th rank (not on the a- or h-file), the key squares are the three squares two ranks in front of it. A white pawn on e4 has the key squares d6, e6 and f6; a pawn on e2 has d4, e4 and f4.

So the attacker's task is to reach a key square, and the defender's task is to keep the attacking king out of all of them. The opposition is the tool for both: the defender takes the opposition in front of the key squares, and the attacker tries to make the defender give way.

Two more facts worth knowing:

- A king on the 6th rank directly in front of its own pawn (not an a- or h-pawn) wins, whoever is to move.
- An a- or h-pawn is drawn if the defending king reaches the corner in front of it: the attacker runs into stalemate.

## example

Kings in opposition on the e-file, White's pawn on e4:

```text
8/4k3/8/4K3/4P3/8/8/8 b - - 0 1
```

**Black to move loses.** White has the opposition. After `1... Kd7`, White steps to the key square: `2. Kf6`, and the pawn will promote. After `1... Kf7`, `2. Kd6` does the same.

**White to move draws.** Change `b` to `w` in the FEN. Now Black has the opposition and keeps it: `1. Kd5 Kd7 2. e5 Ke7 3. e6 Ke8! 4. Kd6 Kd8 5. e7+ Ke8 6. Ke6`, and it is stalemate.

```text
8/4k3/8/4K3/4P3/8/8/8 w - - 0 1
```

## exercise

White's pawn is on e2, White's king on e3, Black's king on e5. What is the result with White to move, and with Black to move?

```text
8/8/8/4k3/8/4K3/4P3/8 w - - 0 1
```

```hint
Find the key squares of a pawn on e2, then see who guards them.
```

```answer
The key squares of the e2 pawn are d4, e4 and f4. Black's king on e5 guards all three.
White to move: a draw. White must give way and cannot reach a key square.
Black to move: White wins. Black must step aside, for example 1... Kd5, and White's king walks to a key square with 2. Kf4.
Both results agree with endgame tablebases (complete computer databases of these positions).
```

## quiz

```quiz
q: Two kings face each other on the d-file with one square between. Who has the opposition?
a: The side that is not to move.
```

```quiz
q: Name the key squares of a white pawn on c3.
a: b5, c5 and d5, the three squares two ranks in front of it.
```

```quiz
q: Why is an a-pawn often a draw even with your king nearby?
a: If the defending king reaches the corner in front of the pawn, it cannot be driven out without stalemate.
```

## mistakes

- **Pushing the pawn too early.** The pawn runs ahead of its king and the defender blocks it. In these endings, the king leads and the pawn follows.
- **Forgetting stalemate.** With the pawn on the 7th rank, a careless king move can leave the defender no legal move. Near the end, check before each move that the defending king can still move.
- **Defending from the side instead of the front.** The attacking king walks onto a key square. Stand in front of the pawn and keep the opposition.

## next

Next, learn how to look back at your own games and learn from them.
