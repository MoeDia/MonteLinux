---
id: chess-skewers
title: Skewers
part: chess
order: 60
minutes: 15
needs: [chess-pins]
---

## idea

A **skewer** is a pin turned round. A bishop, rook or queen attacks a valuable piece, and behind it, on the same line, stands a less valuable piece. The valuable piece has to move out of the way, and the piece behind is lost.

The most forceful skewer attacks the king. A check must be answered, and a king cannot hide behind another piece the way a queen or rook can, so it steps off the line and leaves the piece behind to be taken.

Skewers often happen in the endgame, where kings come out into the open and long lines are empty. Look for them whenever the enemy king and another enemy piece stand on the same rank, file or diagonal with nothing between, or with only one piece you can remove.

The difference from a pin, in one line:

- **Pin:** the less valuable piece is in front; it cannot move.
- **Skewer:** the more valuable piece is in front; it moves, and the one behind falls.

As with pins, only bishops, rooks and queens can skewer.

```term skewer
An attack on a valuable piece that must move away, exposing a less valuable piece behind it on the same line.
```

## example

White to move:

```text
6q1/8/8/3k4/8/8/8/3BK3 w - - 0 1
```

The black king on d5 and queen on g8 share the diagonal d5-e6-f7-g8. White plays `1. Bb3+`. The bishop checks along b3-c4-d5. The king must leave the diagonal (the queen cannot block, because the king stands between), for example `1... Kd4`, and White plays `2. Bxg8`.

## exercise

White to move. Win the black rook.

```text
3r4/8/8/8/3k4/8/6K1/7R w - - 0 1
```

```hint
The black king and rook share a file.
```

```answer
1. Rd1+. The rook checks the king on d4 along the d-file. The king must step off the file (c3, c4, c5, e3, e4 or e5), and then 2. Rxd8 wins the rook.
```

## quiz

```quiz
q: In a skewer, which piece is in front: the more valuable or the less valuable?
a: The more valuable. It moves away and exposes the less valuable piece behind.
```

```quiz
q: Why is a skewer through the king the strongest kind?
a: The king must get out of check, so the opponent has no choice and no time to protect the piece behind.
```

## mistakes

- **Leaving the king and a loose piece on one line in the endgame.** A single check wins the piece. Keep your king and rooks off shared lines when enemy long-range pieces are around.
- **Skewering a defended piece with a more valuable piece.** If your queen skewers a king and a defended rook, you trade queen for rook. Count after the recapture.
- **Mixing up pins and skewers.** The answer to each is different: against a pin you break the line, against a skewer you move the front piece. Check which piece is in front.

## next

Next, learn discovered attacks: one piece moves and uncovers an attack from another.
