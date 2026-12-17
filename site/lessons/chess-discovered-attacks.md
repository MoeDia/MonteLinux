---
id: chess-discovered-attacks
title: Discovered attacks
part: chess
order: 70
minutes: 15
needs: [chess-skewers]
---

## idea

A **discovered attack** happens when one of your pieces moves out of the way and uncovers an attack by a bishop, rook or queen standing behind it. Two pieces now act at once: the one behind attacks along the opened line, and the one that moved can make its own threat.

That double effect is what makes it strong. The opponent can rarely answer both threats.

- **Discovered check:** the uncovered attack is on the king. The opponent must answer the check, and the piece that moved is free to grab something, often the queen.
- **Double check:** the piece that moves also gives check. Two pieces check at once. Blocking or capturing cannot stop both, so the king must move. Double check is the most forcing move in chess.

To find discovered attacks, look for your own pieces standing in front of your bishops, rooks and queen. If the line behind leads to the enemy king or queen, ask what the front piece could do if it moved.

To defend, watch for enemy pieces lined up behind another enemy piece, aimed at your king or queen. Step out of the line before it opens.

```term discovered attack
An attack uncovered when a piece moves off a line, letting a bishop, rook or queen behind it attack along that line.
```

## example

White to move:

```text
q3k3/8/8/8/4B3/8/8/4RK2 w - - 0 1
```

The bishop on e4 stands between White's rook on e1 and Black's king on e8. White plays `1. Bd5+`. The bishop leaves the e-file: the rook now gives check. At the same time the bishop on d5 attacks the queen on a8. Black must answer the check, and nothing can block the e-file, so the king moves. Then `2. Bxa8` wins the queen.

## exercise

In the example, after `1. Bd5+`, list all of Black's legal moves and say why each other king move is illegal.

```answer
Black has three legal moves: Kd7, Kd8 and Kf8.
Ke7 stays on the e-file, still in check from the rook.
Kf7 steps onto the bishop's diagonal d5-e6-f7.
The queen cannot block the e-file or take the rook or bishop: moving it would leave the king in check.
After any of the three, 2. Bxa8 wins the queen.
```

## quiz

```quiz
q: What is the only answer to a double check?
a: A king move. Neither a block nor a capture can stop two checks at once.
```

```quiz
q: In a discovered check, which piece gives the check?
a: The piece behind, whose line was opened. The piece that moved is free to make another threat.
```

## mistakes

- **Missing your own discovered attacks.** You look only at the piece you want to move. Also look at what is lined up behind it.
- **Standing your king or queen on a line with an enemy piece behind another enemy piece.** One move opens the line. Step out of such lines early.
- **Moving the front piece to a harmless square.** The discovery is wasted. Move it with a threat of its own: a check, a capture or an attack on the queen.

## next

Next, learn the principles that guide the first ten moves of a game.
