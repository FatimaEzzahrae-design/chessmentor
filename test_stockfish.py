
from app.chess_engine.stockfish_engine import StockfishEngine


engine = StockfishEngine(depth=12)

try:
    result = engine.analyze_position()

    print("===== ANALYSE STOCKFISH =====")
    print("Position :", result["fen"])
    print("Meilleur coup UCI :", result["best_move_uci"])
    print("Meilleur coup SAN :", result["best_move_san"])
    print("Evaluation :", result["evaluation_cp"], "centipions")
    print("Mat :", result["mate"])
    print("Profondeur :", result["depth"])

finally:
    engine.close()
