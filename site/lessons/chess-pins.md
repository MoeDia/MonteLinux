---
id: chess-pins
title: Pins
part: chess
order: 50
minutes: 15
needs: [chess-forks]
---

## idea

A **pin** happens when a bishop, rook or queen attacks an enemy piece, and behind that piece, on the same line, stands something more valuable. The front piece is stuck: if it moves, the piece behind is exposed.

There are two kinds:

- **Absolute pin:** the piece behind is the king. Moving the pinned piece would put your own king in check, so the move is illegal. The pinned piece cannot move at all off the line.
- **Relative pin:** the piece behind is something valuable, such as the queen or a rook. Moving the pinned piece is legal, but it loses what stands behind.

A pinned piece is also a poor defender. It still attacks squares in the normal way, but if it captures out of the pin, it exposes what is behind.

To use a pin, **attack the pinned piece again**, ideally with a pawn. The pinned piece cannot run, so it falls. To escape a pin, move the piece behind out of the line, block the line, or attack the pinning piece.

Only pieces that move along lines can pin: bishops, rooks and queens. A knight, pawn or king cannot.

```term pin
An attack on a piece that cannot move away without exposing a more valuable piece behind it on the same line.
```

## example

White to move:

```text
4k3/8/2n5/1B6/3P4/8/8/4K3 w - - 0 1
```

The bishop on b5 pins the knight on c6 to the king on e8, along b5-c6-d7-e8. The knight cannot move. White plays `1. d5`, attacking the knight with a pawn. If Black unpins with a king move such as `1... Ke7`, White takes the knight with `2. dxc6`. Black loses the knight either way.

## exercise

A popular opening: `1. d4 Nf6 2. c4 e6 3. Nc3 Bb4`. Can White's knight on c3 move now? Why or why not?

```text
rnbqk2r/pppp1ppp/4pn2/8/1bPP4/2N5/PP2PPPP/R1BQKBNR w KQkq - 2 4
```

```answer
No. The bishop on b4 pins the knight on c3 to the king on e1, along b4-c3-d2-e1 (the d-pawn has left d2). It is an absolute pin, so any knight move is illegal. White usually answers with a move like Qc2, e3 or a3 and lives with the pin, or breaks it later by putting a piece on d2.
```

## quiz

```quiz
q: What is the difference between an absolute and a relative pin?
a: In an absolute pin the piece behind is the king, so moving the pinned piece is illegal. In a relative pin moving it is legal but loses the valuable piece behind.
```

```quiz
q: Which pieces can pin?
a: Bishops, rooks and queens, because they attack along lines.
```

```quiz
q: Your knight is pinned to your king by a bishop. Name two ways out.
a: Any two of: move the king off the line, put another piece between the bishop and the knight, attack or capture the bishop.
```

## mistakes

- **Counting a pinned piece as a defender.** It may not be able to recapture without losing more. Check which of your defenders are pinned.
- **Taking with the pinned piece in a relative pin.** You win a pawn and lose your queen behind it. Look along the line before you capture.
- **Hurrying to break the pin.** Some pins do no harm. Break a pin only when it costs material or the opponent can pile up on the pinned piece.

## next

Next, learn the skewer, the pin turned the other way round.
