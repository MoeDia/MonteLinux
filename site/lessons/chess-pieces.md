---
id: chess-pieces
title: How the pieces move
part: chess
order: 10
minutes: 20
needs: []
---

## idea

Chess is played on 8 × 8 squares. The columns are **files** a to h, the rows are **ranks** 1 to 8, so every square has a name such as e4. White starts on ranks 1 and 2 and moves first.

- **King (K)** moves one square in any direction. It may never move onto a square the opponent attacks.
- **Queen (Q)** moves any distance along a rank, file or diagonal.
- **Rook (R)** moves any distance along a rank or file.
- **Bishop (B)** moves any distance along a diagonal, so it stays on one colour of square for the whole game.
- **Knight (N)** jumps in an L: two squares one way, then one square at a right angle. It is the only piece that jumps over others.
- **Pawn** moves one square straight forward, or two from its starting square. It captures one square diagonally forward. A pawn that reaches the last rank **promotes**: it becomes a queen, rook, bishop or knight of your choice.

Pieces capture by moving onto an enemy piece's square. Only pawns capture differently from how they move.

Three special moves:

- **Castling:** the king moves two squares towards a rook, and that rook jumps to the square the king passed over. Allowed only if neither piece has moved, the squares between them are empty, and the king is not in check, does not pass through an attacked square and does not land on one.
- **En passant:** if a pawn moves two squares and lands right beside an enemy pawn, that enemy pawn may capture it as if it had moved one square. Only on the very next move.
- **Promotion:** described above; most players choose a queen.

```term algebraic notation
The standard way to write moves: the piece letter (none for pawns), then the target square. x means a capture, + check, # checkmate, O-O castling short, O-O-O castling long, e8=Q a promotion. Example: Nxe5 is "knight takes on e5".
```

## example

The starting position in FEN, a one-line text form of a position used by chess programs:

```text
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

Capital letters are White's pieces, small letters Black's, digits count empty squares, and `/` separates ranks from 8 down to 1. A common start:

```text
1. e4 e5 2. Nf3 Nc6 3. Bc4 Bc5
```

White pushes the e-pawn two squares, Black does the same, then both sides bring out a knight and a bishop.

## exercise

A white knight stands alone on d4 (kings on e1 and e8). List every square it can move to.

```text
4k3/8/8/8/3N4/8/8/4K3 w - - 0 1
```

```answer
Eight squares: b3, b5, c2, c6, e2, e6, f3, f5. A knight in the centre reaches eight squares; in a corner, such as a1, only two (b3 and c2).
```

## quiz

```quiz
q: Your king has moved once and returned to its square. May you castle later?
a: No. Castling needs a king and a rook that have never moved in the game.
```

```quiz
q: Black's pawn moves from d7 to d5 and lands beside your pawn on e5. What may you do, and when?
a: Capture it en passant: exd6, moving your pawn to d6 and removing the pawn on d5. Only on your very next move.
```

```quiz
q: What does Bxf7+ mean?
a: A bishop captures on f7 and gives check.
```

## mistakes

- **Moving the king next to the enemy king.** Kings may never stand side by side, because each would attack the other. Keep at least one square between them.
- **Forgetting that pawns capture diagonally.** A pawn cannot take the piece straight in front of it; it is simply blocked. It takes only one square diagonally forward.
- **Castling out of or through check.** It is illegal. Deal with the check first, and castle later if the conditions still hold.

## next

Next, learn what check and checkmate are, and the three ways to answer a check.
