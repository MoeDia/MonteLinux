---
id: chess-analyse-games
title: Analyse your own games
part: chess
order: 110
minutes: 25
needs: [chess-endgame-basics]
---

## idea

You learn most from your own games, especially the ones you lose. A short review after each game, done in the same order every time, turns mistakes into lessons.

1. **Write down your thoughts first.** Right after the game, before any engine, note what you were planning and where you felt unsure. Your memory of what you were thinking fades in minutes.
2. **Replay the game on your own.** Go through the moves and find the **turning points**: where the game changed from even to better, or from better to lost. Ask at each: what did I miss?
3. **Name each mistake.** Most mistakes fall into a few groups: a piece left undefended, a tactic missed (fork, pin, skewer, discovered attack), a threat of the opponent not seen, or a weak plan. Write the group next to the move.
4. **Only then ask an engine.** A chess engine shows where the evaluation jumped. Compare its turning points with yours. Where it disagrees, find out why by playing its suggested line on the board; do not just read the numbers.
5. **Keep one lesson.** End the review with one sentence you can use next game, such as "before each move, check what the opponent's last move attacks".

The best single habit during play is a short check before every move: **checks, captures and threats** for both sides. It takes a few seconds and catches many simple oversights.

```term evaluation
An engine's estimate of who stands better, in pawns. +1.0 means White is about a pawn better, -1.0 that Black is. A forced mate is shown as the number of moves to mate instead.
```

## example

A short game with two turning points:

```text
1. e4 e5 2. Nf3 d6 3. Bc4 Bg4 4. Nc3 g6 5. Nxe5 Bxd1 6. Bxf7+ Ke7 7. Nd5#
```

- Move 4, Black: `4... g6` does nothing for the e5 pawn, which is attacked by the knight on f3 and defended only by d6. The pawn is not really safe because of a hidden tactic: the bishop on g4 is loose.
- Move 5, Black: `5... Bxd1??` takes the queen but allows mate in two. White's knights and bishop mate the king on e7.

The note to keep: "Before taking a big prize, check the opponent's checks."

## exercise

In the game above, after `5. Nxe5`, what should Black have played instead of `5... Bxd1`, and what is the result?

```text
rn1qkbnr/ppp2p1p/3p2p1/4N3/2B1P1b1/2N5/PPPP1PPP/R1BQK2R b KQkq - 0 5
```

```answer
5... dxe5, taking the knight. White replies 6. Qxg4, winning the bishop back. White has won the e5 pawn and stands clearly better, which is bad for Black but far better than being mated.
The real fix came a move earlier: 4... Nf6 or 4... Nc6 develops a piece, and Black is only slightly worse. With Nf6 the knight also guards d5, the mating square.
```

## quiz

```quiz
q: Why write down your thoughts before using the engine?
a: You forget what you were thinking within minutes, and the engine's answers will colour your memory. Your thinking is what you need to fix.
```

```quiz
q: What three things do you check before every move?
a: Checks, captures and threats, for both sides.
```

```quiz
q: What is a turning point in a game?
a: A move where the evaluation changes a lot, for example from equal to lost.
```

## mistakes

- **Reviewing only with the engine.** You see the numbers, not your thinking. Replay the game yourself first.
- **Looking only at the last blunder.** The game was often lost earlier, by a weaker move that made the blunder possible. Look for the first turning point.
- **Reviewing only wins.** Losses hold more lessons. Review every loss, even briefly.

## next

Next, learn how to use the puzzles to train the tactics you have just met.
