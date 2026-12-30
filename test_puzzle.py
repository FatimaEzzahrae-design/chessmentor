
import pandas as pd
import chess

DATASET_PATH = (
    r"C:\Users\afras\Downloads\lichess_db_puzzle.csv"
    r"\lichess_db_puzzle.csv"
)

# Lire uniquement le premier puzzle
df = pd.read_csv(DATASET_PATH, nrows=1)
puzzle = df.iloc[0]

# Récupérer les données
fen = puzzle["FEN"]
moves = puzzle["Moves"].split()

board = chess.Board(fen)

print("===== POSITION INITIALE =====")
print(board)

# Le premier coup est joué automatiquement
setup_move = chess.Move.from_uci(moves[0])

if setup_move not in board.legal_moves:
    raise ValueError("Le coup de préparation est illégal.")

board.push(setup_move)

print("\n===== POSITION À PRÉSENTER AU JOUEUR =====")
print(board)

print("\nFEN de l'exercice :", board.fen())

# Les coups restants constituent la solution
solution = moves[1:]

print("\n===== SOLUTION =====")

for move_uci in solution:

    move = chess.Move.from_uci(move_uci)

    if move not in board.legal_moves:
        raise ValueError(f"Coup illégal dans la solution : {move_uci}")

    print(board.san(move))
    board.push(move)

print("\nPuzzle vérifié avec succès !")
