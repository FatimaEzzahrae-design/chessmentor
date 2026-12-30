
import chess
import chess.engine
from pathlib import Path


class StockfishEngine:

    def __init__(self, depth=12):

        # Déterminer le chemin du projet
        project_root = Path(__file__).resolve().parents[2]

        # Chemin de l'exécutable Stockfish
        self.engine_path = (
            project_root / "stockfish" / "stockfish.exe"
        )

        if not self.engine_path.exists():
            raise FileNotFoundError(
                f"Stockfish introuvable : {self.engine_path}"
            )

        # Lancer Stockfish depuis Python
        self.engine = chess.engine.SimpleEngine.popen_uci(
            str(self.engine_path)
        )

        self.depth = depth

    def analyze_position(self, fen=None, root_moves=None):

        # Créer l'échiquier
        board = chess.Board(fen) if fen else chess.Board()

        # Analyser la position
        info = self.engine.analyse(
            board,
            chess.engine.Limit(depth=self.depth),
            root_moves=root_moves
        )

        # Récupérer le meilleur coup
        best_move = info["pv"][0]

        score = info["score"].pov(board.turn)

        return {
            "fen": board.fen(),
            "best_move_uci": best_move.uci(),
            "best_move_san": board.san(best_move),
            "evaluation_cp": score.score(),
            "mate": score.mate(),
            "depth": info["depth"],
            "principal_variation": [
                move.uci() for move in info.get("pv", [])
            ]
        }

    def close(self):
        self.engine.quit()
