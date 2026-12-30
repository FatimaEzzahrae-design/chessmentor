
import chess


class MoveAnalyzer:

    def __init__(self, stockfish_engine):
        self.stockfish = stockfish_engine

    def analyze_move(self, board, played_move):

        # Vérifier que le coup est légal
        if played_move not in board.legal_moves:
            raise ValueError("Coup illégal !")

        # Sauvegarder les informations de la position
        fen_before = board.fen()
        player = board.turn

        played_move_san = board.san(played_move)

        piece = board.piece_at(played_move.from_square)

        piece_name = {
            chess.PAWN: "pion",
            chess.KNIGHT: "cavalier",
            chess.BISHOP: "fou",
            chess.ROOK: "tour",
            chess.QUEEN: "dame",
            chess.KING: "roi"
        }[piece.piece_type]

        # 1. Analyse libre : meilleur coup de Stockfish
        best_analysis = self.stockfish.analyze_position(
            fen_before
        )

        # 2. Analyse contrainte : coup réellement joué
        played_analysis = self.stockfish.analyze_position(
            fen_before,
            root_moves=[played_move]
        )

        # Les deux scores sont exprimés du point de vue
        # du joueur qui devait jouer.
        best_score = best_analysis["evaluation_cp"]
        played_score = played_analysis["evaluation_cp"]

        # 3. Calcul de la perte en centipions
        if best_score is None or played_score is None:
            cpl = None
        else:
            cpl = max(0, best_score - played_score)

        # 4. Classification provisoire
        classification = (
            self.classify_move(cpl)
            if cpl is not None
            else "Position avec mat"
        )

        return {
            "fen_before": fen_before,
            "played_move": played_move.uci(),
            "played_move_san": played_move_san,
            "piece_moved": piece_name,
            "best_move": best_analysis["best_move_uci"],
            "best_move_san": best_analysis["best_move_san"],
            "best_score": best_score,
            "played_score": played_score,
            "centipawn_loss": cpl,
            "classification": classification,
            "principal_variation": best_analysis[
                "principal_variation"
            ]
        }

    def classify_move(self, cpl):

        if cpl <= 10:
            return "Excellent"
        elif cpl <= 30:
            return "Bon"
        elif cpl <= 70:
            return "Imprécision"
        elif cpl <= 150:
            return "Erreur"
        else:
            return "Gaffe"
