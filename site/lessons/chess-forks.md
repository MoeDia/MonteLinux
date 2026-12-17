---
id: chess-forks
title: Forks
part: chess
order: 40
minutes: 15
needs: [chess-check-mate]
---

## idea

A **fork** is one piece attacking two or more enemy pieces at the same time. The opponent can usually save only one, so you win the other.

Every piece can fork, but the knight is the most famous forker: it attacks in a pattern the other pieces cannot copy, so it can attack a queen or rook without being attacked back. Pawns fork too, and a pawn fork of two pieces is cheap, because the pawn is worth so little.

A fork is strongest when one of the targets is the king. A check must be answered, so the opponent has no time to save the other piece.

To find forks, look for two enemy pieces that are:

- **undefended**, or worth more than your forking piece;
- a knight's jump, or one line, away from a common square you can reach safely.

Also look for forks against you. Before each move, ask which of your pieces are undefended and whether an enemy knight could reach a square that hits two of them.

```term fork
A move in which one piece attacks two or more enemy pieces at once.
```

## example

White to move:

```text
r3k3/8/8/1N6/8/8/8/4K3 w - - 0 1
```

`1. Nc7+` attacks the king on e8 and the rook on a8 at once. Black must answer the check, for example `1... Kd7`, and White takes the rook with `2. Nxa8`.

## exercise

White to move. Two black knights stand side by side. Win one of them.

```text
4k3/8/8/2n1n3/8/3P4/8/7K w - - 0 1
```

```hint
A pawn captures diagonally forward.
```

```answer
1. d4. The pawn attacks c5 and e5 at once, and no black piece attacks d4. Black can move only one knight away; White captures the other next move. At worst Black takes the pawn back with the saved knight (for example 1... Ned3 2. dxc5 Nxc5), and White has still won a knight for the pawn.
```

## quiz

```quiz
q: Why is a fork that includes a check so strong?
a: The check must be answered first, so the opponent has no time to save the second piece.
```

```quiz
q: White: queen d1, king e1. Black: king g8, rook a8, nothing else. White to move. Which queen move forks king and rook? FEN r5k1/8/8/8/8/8/8/3QK3 w - - 0 1
a: 1. Qd5+. The queen checks g8 along the diagonal d5-g8 and attacks a8 along the diagonal d5-a8. After the king moves, 2. Qxa8.
```

## mistakes

- **Forking pieces that are defended and worth less than the forker.** A queen forking two defended knights wins nothing. Count what you win after the recapture.
- **Landing the forking piece on an attacked square.** The opponent just takes it. Check that the forking square is safe.
- **Leaving pieces undefended.** Loose pieces are what forks feed on. Keep your pieces protected, or out of a knight's reach.

## next

Next, learn the pin: a piece that cannot move without exposing something more valuable behind it.
