
import chess

from app.chess_engine.stockfish_engine import StockfishEngine
from app.analysis.move_analyzer import MoveAnalyzer
from app.pedagogy.llm_agent import LLMAgent
from app.pedagogy.explanation import ExplanationGenerator


engine = StockfishEngine(depth=12)
analyzer = MoveAnalyzer(engine)

llm = LLMAgent()
explainer = ExplanationGenerator(llm)

board = chess.Board()

try:
    played_move = chess.Move.from_uci("g2g4")

    # Analyse avec Stockfish
    analysis = analyzer.analyze_move(board, played_move)

    # Explication avec Qwen
    explanation = explainer.generate_explanation(
        analysis,
        player_level="Débutant"
    )

    print("===== ANALYSE STOCKFISH =====")
    print(analysis)

    print("\n===== EXPLICATION DE QWEN =====")
    print(explanation)

finally:
    engine.close()
