---
id: chess-basic-mates
title: Mate with king and queen, king and rook
part: chess
order: 30
minutes: 25
needs: [chess-check-mate]
---

## idea

Many games end with one side left with a queen or a rook against a bare king. You must know how to finish these, or the game slips into a draw. From any start, king and queen mate in at most 10 moves, and king and rook in at most 16, with best play.

Both mates follow the same plan:

1. **Drive the enemy king to the edge** of the board. Mate is only possible there.
2. **Bring your own king up.** A queen or rook alone cannot mate; your king must guard the squares next to the enemy king.
3. **Deliver mate along the edge.**

**King and queen.** Place the queen a knight's jump away from the enemy king. This takes away its squares without giving check. Each time the king steps back, follow it with the queen, again a knight's jump away, until it is on the edge. Then stop chasing, bring your king closer, and mate.

**King and rook.** Use the rook to cut the board: the enemy king cannot cross the rook's rank or file. Bring your king closer. When the two kings stand face to face with one square between them, check with the rook along the line between: the enemy king must step back one rank. Repeat until it is on the edge, then mate.

Watch for stalemate every move in both endings. The enemy king must always have a legal move until the move you mate.

## example

The final mate with a rook. Black's king is in the corner on a8; White's king stands on b6, guarding a7, b7 and c7:

```text
k7/8/1K6/8/8/8/8/7R w - - 0 1
```

`1. Rh8#`. The rook attacks the whole 8th rank, including b8. White's king on b6 covers a7 and b7. Black has no square: checkmate.

## exercise

White to move. Find the mate in one, and find the two queen moves that would stalemate instead.

```text
k7/8/1K6/8/8/8/2Q5/8 w - - 0 1
```

```answer
Mate: 1. Qc8#. The queen checks along the 8th rank and covers b8; White's king covers a7 and b7.
Stalemates: 1. Qc7 and 1. Qh2. Both take b8 away (Qc7 also a7) without giving check, and the king on b6 already covers a7 and b7, so Black has no legal move.
1. Qa4+ is check but not mate: the king escapes to b8.
```

## quiz

```quiz
q: Why can't a queen mate a lone king on her own?
a: The king can always step next to her or away from her lines. Your own king must cover the escape squares near the enemy king.
```

```quiz
q: In the king and rook mate, what does the rook do while your king walks up?
a: It cuts the board along a rank or file so the enemy king cannot cross it, and it stays out of reach of the enemy king.
```

```quiz
q: Where must the enemy king be for these mates?
a: On the edge of the board.
```

## mistakes

- **Endless checks with the queen.** The enemy king just walks around. Use quiet queen moves, a knight's jump away, to shrink its space.
- **Stalemating at the end.** It usually happens when the king is in a corner and the queen takes its last squares. Before each move, check that Black still has a legal move.
- **Leaving the rook where the king can take it.** Keep the rook far from the enemy king; a rook at the other end of its line is just as strong.

## next

Next, learn the fork: one piece attacking two targets at once.
