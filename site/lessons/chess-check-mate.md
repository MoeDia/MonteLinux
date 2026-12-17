---
id: chess-check-mate
title: Check, checkmate and stalemate
part: chess
order: 20
minutes: 15
needs: [chess-pieces]
---

## idea

A king is in **check** when an enemy piece attacks it. You must get out of check at once; no other move is legal. There are exactly three ways:

1. **Move the king** to a square that is not attacked.
2. **Block** the attack by putting a piece between (impossible against a knight or a pawn, or an attacker right next to the king).
3. **Capture** the checking piece.

If none of the three works, it is **checkmate** and the game is over: the side that gave mate wins. The king is never actually captured.

**Stalemate** is different: the side to move is *not* in check but has no legal move. Stalemate is a draw. It matters most when you are winning: with a big material advantage, a careless move that leaves the opponent no legal move throws the win away.

Other draws: both players agree; the same position appears three times with the same player to move; fifty moves by each side pass with no capture and no pawn move; or neither side has enough pieces left to give mate (for example king against king, or king and bishop against king).

When the opponent checks you, check all three ways out before you choose. The best answer is often a capture or a block, not a king move.

## example

The back rank mate. Black's king is walled in by its own pawns:

```text
6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1
```

White plays `1. Ra8#`. The rook attacks g8 along the 8th rank. The king cannot move (f7, g7 and h7 hold its own pawns, f8 and h8 are on the rook's rank), nothing can block, and nothing can capture the rook. Checkmate.

## exercise

The shortest possible game. After `1. f3 e5 2. g4`, Black to move has mate in one. Find it.

```text
rnbqkbnr/pppp1ppp/8/4p3/6P1/5P2/PPPPP2P/RNBQKBNR b KQkq - 0 2
```

```answer
1... Qh4#. The queen checks along the diagonal h4-g3-f2-e1.
Move the king? d1, f1, d2 and e2 hold White's own pieces, and f2 is attacked by the queen.
Block? No White piece can reach g3 or f2.
Capture? Nothing attacks h4.
So it is checkmate after only two moves by White.
```

## quiz

```quiz
q: Name the three ways to get out of check.
a: Move the king, block the check, or capture the checking piece.
```

```quiz
q: Black to move: king h8; White: queen f7, king g6. Black is not in check. What is the result? FEN 7k/5Q2/6K1/8/8/8/8/8 b - - 0 1
a: Stalemate, a draw. Black is not in check but every king move (g8, g7, h7) is attacked.
```

```quiz
q: Can you block a check from a knight?
a: No. A knight jumps, so there is no square between. Move the king or capture the knight.
```

## mistakes

- **Only looking at king moves when in check.** You miss a block or a capture that keeps your position together. Check all three answers.
- **Stalemating when winning.** With a queen against a bare king it is easy to take every square without giving check. Before each move, ask: will the opponent have a legal move?
- **Forgetting your back rank.** With all three pawns in front of the castled king unmoved, a rook or queen on the back rank can mate. Give the king an escape square, for example with h3, when there is time.

## next

Next, learn to force checkmate with a king and queen, or a king and rook, against a lone king.
