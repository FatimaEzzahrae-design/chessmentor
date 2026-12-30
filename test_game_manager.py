
import chess

from app.chess_engine.stockfish_engine import StockfishEngine
from app.analysis.move_analyzer import MoveAnalyzer
from app.pedagogy.llm_agent import LLMAgent
from app.pedagogy.explanation import ExplanationGenerator
from app.game.game_manager import GameManager


engine = StockfishEngine(depth=12)

try:
    analyzer = MoveAnalyzer(engine)

    llm = LLMAgent()
    explainer = ExplanationGenerator(llm)

    game = GameManager(analyzer, explainer)

    print("===== NOUVELLE PARTIE =====")

    print(game.new_game(chess.WHITE))

    print("\n===== TOUR DU JOUEUR =====")

    result = game.play_player_move("e2e4")

    print("Coup du joueur :", result["played_move"])

    print("Explication :", result["explanation"])

    if result["ai_move"] is not None:
        print("\n===== RÉPONSE DE STOCKFISH =====")
        print("Coup de l'IA :", result["ai_move_san"])

    print("\n===== ÉTAT DE LA PARTIE =====")

    print("Nouvelle position :", result["fen"])
    print("Partie terminée :", result["game_over"])
    print("Résultat :", result["result"])

finally:
    engine.close()


import chess


def display_status(board):

    print("Position :", board.fen())

    if board.is_checkmate():
        print("État : Échec et mat")
    elif board.is_stalemate():
        print("État : Pat")
    elif board.is_check():
        print("État : Échec")
    elif board.is_game_over():
        print("État : Partie terminée (nulle)")
    else:
        print("État : Partie en cours")

    print("Partie terminée :", board.is_game_over())
    print("Résultat :", board.result())


# Test 1 : position initiale
print("\n===== TEST 1 : PARTIE EN COURS =====")
board = chess.Board()
display_status(board)


# Test 2 : échec et mat
print("\n===== TEST 2 : ÉCHEC ET MAT =====")
board = chess.Board("7k/6Q1/6K1/8/8/8/8/8 b - - 0 1")
display_status(board)


# Test 3 : pat
print("\n===== TEST 3 : PAT =====")
board = chess.Board("7k/5Q2/6K1/8/8/8/8/8 b - - 0 1")
display_status(board)

