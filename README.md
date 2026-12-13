# Chess Engine

A chess game written in Python with a hand-built Pygame board.

## Features
- Custom Pygame GUI that renders the board and SVG pieces at 640×640
- Move generation for every piece (sliding moves for rooks, bishops and queens, knight jumps, pawn pushes and captures, king moves)
- Turn handling, piece selection and capturing
- Pawn promotion and king-safety checks (work in progress)

## Run it
```bash
pip install pygame
python game.py
```

## Roadmap
- Full legal-move validation (check, checkmate, stalemate)
- Castling and en passant
- A search-based engine (minimax with alpha-beta pruning) to play against
