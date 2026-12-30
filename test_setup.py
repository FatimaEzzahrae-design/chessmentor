
import chess
import fastapi
import uvicorn

# Création d'un échiquier
board = chess.Board()

print("=== TEST DE L'ENVIRONNEMENT ===")

print("Python-chess fonctionne !")
print("Position initiale :", board.fen())

print("Nombre de coups légaux :", board.legal_moves.count())

print("FastAPI fonctionne !")
print("Uvicorn fonctionne !")

print("=== TOUS LES TESTS SONT TERMINÉS ===")
