---
id: chess-pawn-structure
title: Pawn structure basics
part: chess
order: 90
minutes: 20
needs: [chess-opening-principles]
---

## idea

Pawns cannot move backwards, so every pawn move changes the position for good. The pattern the pawns make, the **pawn structure**, often decides where the pieces belong and who stands better in the endgame. A few words describe most of it:

- **Pawn island:** a group of pawns on neighbouring files, with no pawns of the same colour on the files beside the group. Fewer islands is usually better: pawns in one group can defend each other.
- **Isolated pawn:** a pawn with no pawn of its own colour on either neighbouring file. No pawn can ever defend it, so it needs pieces to guard it, and the square in front of it is a good home for an enemy piece.
- **Doubled pawns:** two pawns of one colour on the same file. The front one blocks the back one, and they cannot defend each other.
- **Backward pawn:** a pawn whose neighbours have moved further forward, so it cannot be defended by a pawn, and the square in front of it is controlled by the enemy.
- **Passed pawn:** a pawn with no enemy pawn in front of it on its own file or on either neighbouring file. Only pieces can stop it from promoting. Passed pawns grow stronger as the endgame nears.
- **Pawn chain:** pawns on a diagonal, each defending the next, such as d4 and e5 for White. The front pawns are protected; the base of the chain is the point to attack.

None of these is good or bad in itself. An isolated pawn can give space and open lines; doubled pawns can open a file for a rook. But they are the first things to look at when you judge a position.

## example

```text
4k3/pp3ppp/8/3P4/8/8/P4PPP/4K3 w - - 0 1
```

White's pawns: a2, d5, f2, g2, h2. Black's pawns: a7, b7, f7, g7, h7.

- White has **three islands**: a2; d5; f2-g2-h2. Black has **two**: a7-b7; f7-g7-h7.
- d5 is **isolated**: White has no pawn on the c- or e-file.
- d5 is also **passed**: no black pawn on the c-, d- or e-file stands in front of it.
- Black's a- and b-pawns form a majority on the queenside, two against one, which can one day create a passed pawn of their own.

## exercise

Describe the pawn structure: which pawns are doubled, how many islands each side has, and whether any pawn is passed.

```text
4k3/p1p2ppp/1p6/8/2P5/2P5/P4PPP/4K3 w - - 0 1
```

```answer
Doubled: White's c3 and c4.
Islands: White has three (a2; c3-c4; f2-g2-h2). Black has two (a7-b6-c7; f7-g7-h7).
Passed pawns: none. White's c4 faces Black's b6 and c7 ahead of it; Black's a7 faces White's a2; the kingside pawns face each other.
Also isolated: White's a2 (no white pawn on the b-file) and the doubled c-pawns (no white pawns on the b- or d-file).
```

## quiz

```quiz
q: What makes a pawn passed?
a: No enemy pawn stands in front of it on its own file or on either neighbouring file.
```

```quiz
q: Why are fewer pawn islands usually better?
a: Pawns in one group can defend each other; every extra island is a pawn group that only pieces can defend.
```

```quiz
q: Where do you attack a pawn chain?
a: At its base, the rearmost pawn, which no pawn defends.
```

## mistakes

- **Pushing pawns without a reason.** Every push leaves squares behind that no pawn can guard again. Move a pawn for a purpose: the centre, space, opening a line, or making room for a piece.
- **Trading into an endgame with a bad structure.** Weak pawns matter most when the pieces are gone. Before trading pieces, compare the pawn structures.
- **Ignoring a passed pawn.** It can cost a whole piece late in the game. Block it early, ideally with a knight or bishop on the square in front.

## next

Next, learn the first endgame ideas: the opposition and key squares in king and pawn endings.
