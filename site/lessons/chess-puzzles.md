---
id: chess-puzzles
title: How to use the puzzles
part: chess
order: 120
minutes: 15
needs: [chess-analyse-games]
---

## idea

A puzzle is a position from a real game where one side has a winning idea: a mate, a fork, a pin, a won piece. Solving many of them trains your eyes to see these patterns in your own games.

The site holds 600 puzzles from a public collection of positions taken from online games. Each has:

- a **rating**, its difficulty: 100 puzzles in each band from 600 to 2400 (600-899, 900-1199, and so on up to 2100-2399);
- **themes**, the ideas inside it, such as `fork`, `pin`, `mateIn2` or `endgame`.

How a puzzle runs: the puzzle begins with your opponent's move, which is played for you. Then it is your turn, and you play the side that has the winning idea. If the solution is several moves long, the opponent's replies are played for you in between. Every move of yours must be the right one, except that in a mate in one, any move that mates counts.

How to solve:

1. **Look before you touch.** Find every check, capture and threat for both sides.
2. **Look at the opponent's last move.** What did it attack? What did it leave undefended?
3. **Calculate the whole line** to the end in your head, then play it.
4. **When you miss one,** play through the solution slowly and name the theme. That is where the learning happens.

Start in the lowest band. Move up a band when most puzzles in yours feel clear within a few minutes. Ten puzzles solved carefully teach more than fifty guessed.

## example

A puzzle rated 643, themes `mateIn1`, `pin` and `smotheredMate`. The position before the opponent's move:

```text
rnb1k2r/ppppqppp/8/4n3/1bP5/1P4P1/P2NPP1P/R1BQKBNR w KQkq - 3 7
```

The opponent (White) plays `7. Nf3`, attacking your knight on e5. You play Black. The solution is `7... Nxf3#`.

Why it is mate: the knight on f3 checks the king on e1. Every square around the king is filled by White's own pieces. Two White pieces attack f3, but both are pinned to the king: the knight on d2 by your bishop on b4, and the pawn on e2 by your queen on e7. Neither may capture.

## exercise

A puzzle rated 702, from the same band. The opponent (Black) has just played `15... a5`. You play White. Find the mate in one.

```text
r3k2r/1p1qpp1p/6p1/p2P4/1b1QP3/8/P4PPP/2R2KNR w kq - 0 16
```

```hint
Look along the long diagonal from your queen.
```

```answer
16. Qxh8#. The queen takes the rook on h8 along the diagonal d4-h8 and checks the king on e8 along the 8th rank. The king cannot go to f8 or d8 (both on the queen's line), d7, e7 and f7 hold Black's own pieces, and nothing can block f8 or g8 or take the queen.
Black's last move, 15... a5, ignored the threat to h8: the rook there was defended only by the king.
```

## quiz

```quiz
q: Whose move is the first move of a puzzle?
a: The opponent's. Your solution starts with the second move.
```

```quiz
q: You keep missing puzzles in your band. What do you do?
a: Go back a band, and play through every missed solution slowly, naming its theme.
```

```quiz
q: What three things do you look for before moving in a puzzle?
a: Checks, captures and threats, for both sides.
```

## mistakes

- **Moving the first piece that looks good.** You often miss a stronger move or the opponent's defence. Calculate the whole line before you play.
- **Rushing through many puzzles.** Guessing trains guessing. Solve fewer, carefully.
- **Skipping missed puzzles.** The miss is the lesson. Replay the solution and name the theme before moving on.

## next

Next, play a game against the engine and review it with the steps from the lesson on analysing your own games.
