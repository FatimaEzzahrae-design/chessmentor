
import chess

from app.chess_engine.stockfish_engine import StockfishEngine
from app.analysis.move_analyzer import MoveAnalyzer


engine = StockfishEngine(depth=12)
analyzer = MoveAnalyzer(engine)

board = chess.Board()

try:
    # Le joueur blanc joue e4
    played_move = chess.Move.from_uci("g2g4")

    result = analyzer.analyze_move(board, played_move)

    print("===== ANALYSE DU COUP =====")
    print("Coup joué :", result["played_move"])
    print("Meilleur coup :", result["best_move"])
    print("Meilleure évaluation :", result["best_score"])
    print("Évaluation après le coup :", result["played_score"])
    print("Perte de centipions :", result["centipawn_loss"])
    print("Classification :", result["classification"])


finally:
    engine.close()
