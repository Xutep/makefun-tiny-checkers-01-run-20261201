# Tiny checkers engine (4 KB Python)

A checkers engine (English draughts) in a single `main.py` under 4,096
bytes. Bitboard move generation, alpha-beta search with a transposition
table, killer move and capture ordering, quiescence over forced
captures, and the house-style evaluation (material 100/130, piece-square
terms, endgame trade bonus). Iterative deepening to a fixed node budget
(15,000 nodes a move), so play is fully deterministic. Talks to the
make.fun env over HTTP only.
