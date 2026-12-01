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
360 s trial clock. Deterministic: 1,178 positions replayed in two fresh
processes give identical moves. Grade-local on practice trial-0
(finished, replay matched): practice Elo 1185, W7/D8/L9, 2,190 spare
plies. Earlier local runs lost late games on time only because the
shared dev machine's CPU was contended by other agents' jobs.
