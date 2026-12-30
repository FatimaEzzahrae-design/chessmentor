
from app.exercises.dataset_preprocessor import (
    has_tactical_theme,
    get_difficulty
)

print("===== TEST DES THÈMES =====")

print(has_tactical_theme("fork short middlegame"))
print(has_tactical_theme("advantage endgame short"))
print(has_tactical_theme("mateIn2 middlegame"))

print("\n===== TEST DES NIVEAUX =====")

print(get_difficulty(950))
print(get_difficulty(1500))
print(get_difficulty(1900))

from app.exercises.dataset_preprocessor import is_valid_puzzle

fen = "r6k/pp2r2p/4Rp1Q/3p4/8/1N1P2R1/PqP2bPP/7K b - - 0 24"

moves = "f2g3 e6e7 b2b1 b3c1 b1c1 h6c1"

print("Puzzle valide :", is_valid_puzzle(fen, moves))