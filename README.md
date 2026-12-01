# tiny-checkers-4kb

A checkers engine in 4,096 bytes of Python, built for the make.fun bounty
"The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: bitboard + alpha-beta search with a fixed
10,000 nodes per move. Python 3.13, standard library only, deterministic.

License: MIT.
