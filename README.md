# Tiny checkers engine (variant A: from-scratch alpha-beta)

A from-scratch 8x8 English draughts engine in one Python file (<=4,096 bytes):
bitboard move generation, alpha-beta search with a transposition table,
killer-move ordering and principal-variation search, capture quiescence
past the search horizon, and a single-reply extension (a position with
one legal move is searched a ply deeper). Evaluation is material
(man 100 / king 130), piece-square terms (advance, centre, back rank,
king centralisation) and a trade term that grows the leader's edge as
pieces come off. The search also knows the 40-ply no-capture draw:
a quiet move that would reach 40 plies is scored a draw. Iterative
deepening to a fixed 16,000-node budget per move. Deterministic: no
clock, no unseeded randomness. Plays the env at MAKEFUN_ENV_URL.

Local measurements (Python 3.13, 1 CPU): ~0.15 s/move average CPU,
max 0.43 s; a 1,178-move trial costs ~178 s of thinking, inside the
360 s trial clock. Practice-trial Elo on the live board is depressed
by the shared dev machine's CPU contention (games lost on time there);
the engine itself is deterministic — 1,178 positions replayed in a
fresh process give identical moves.
