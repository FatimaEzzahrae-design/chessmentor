
import chess


class GameManager:

    def __init__(self, move_analyzer, explanation_generator):

        self.board = chess.Board()

        self.move_analyzer = move_analyzer
        self.explanation_generator = explanation_generator

        self.player_color = chess.WHITE

        self.move_history = []

    def new_game(self, player_color=chess.WHITE):

        self.board = chess.Board()

        self.player_color = player_color

        self.move_history = []

        result = {
            "fen": self.board.fen(),
            "player_color": (
                "Blancs" if player_color == chess.WHITE
                else "Noirs"
            ),
            "status": "En cours",
            "ai_move": None
        }

        # Si le joueur choisit les Noirs,
        # Stockfish commence la partie.
        if player_color == chess.BLACK:
            ai_result = self.play_ai_move()
            result["ai_move"] = ai_result

            result["fen"] = self.board.fen()
            result["status"] = (
                "Terminée" if self.board.is_game_over()
                else "En cours"
            )

        return result

    def play_player_move(self, move_uci):

        # Vérifier que la partie n'est pas terminée
        if self.board.is_game_over():
            raise ValueError("La partie est déjà terminée.")

        # Vérifier que c'est le tour du joueur
        if self.board.turn != self.player_color:
            raise ValueError("Ce n'est pas le tour du joueur.")

        # Convertir le coup UCI
        move = chess.Move.from_uci(move_uci)

        # Vérifier que le coup est légal
        if move not in self.board.legal_moves:
            raise ValueError("Coup illégal !")

        # Analyser le coup avant de modifier la position
        analysis = self.move_analyzer.analyze_move(
            self.board,
            move
        )

        # Générer l'explication pédagogique
        explanation = (
            self.explanation_generator.generate_explanation(
                analysis
            )
        )

        # Appliquer le coup du joueur
        self.board.push(move)

        self.move_history.append(move.uci())

        # Vérifier si la partie est terminée
        if self.board.is_game_over():

            return {
                "played_move": move.uci(),
                "analysis": analysis,
                "explanation": explanation,
                "ai_move": None,
                "fen": self.board.fen(),
                "game_over": True,
                "result": self.board.result()
            }

        # Faire jouer Stockfish automatiquement
        ai_result = self.play_ai_move()

        return {
            "played_move": move.uci(),
            "analysis": analysis,
            "explanation": explanation,
            "ai_move": ai_result["ai_move"],
            "ai_move_san": ai_result["ai_move_san"],
            "fen": self.board.fen(),
            "game_over": self.board.is_game_over(),
            "result": self.board.result()
            if self.board.is_game_over() else None
        }

    def play_ai_move(self):

        # Vérifier que la partie n'est pas terminée
        if self.board.is_game_over():
            raise ValueError("La partie est déjà terminée.")

        # Vérifier que c'est le tour de l'IA
        if self.board.turn == self.player_color:
            raise ValueError("Ce n'est pas le tour de l'IA.")

        # Demander à Stockfish de choisir un coup
        ai_analysis = self.move_analyzer.stockfish.analyze_position(
            self.board.fen()
        )

        # Récupérer le meilleur coup
        move = chess.Move.from_uci(
            ai_analysis["best_move_uci"]
        )

        # Vérifier le coup proposé
        if move not in self.board.legal_moves:
            raise ValueError("Stockfish a proposé un coup illégal.")

        # Convertir le coup en notation SAN
        move_san = self.board.san(move)

        # Appliquer le coup de l'IA
        self.board.push(move)

        self.move_history.append(move.uci())

        return {
            "ai_move": move.uci(),
            "ai_move_san": move_san,
            "fen": self.board.fen(),
            "game_over": self.board.is_game_over()
        }

    
    def get_game_status(self):

        if self.board.is_checkmate():
            status = "Échec et mat"

        elif self.board.is_stalemate():
            status = "Pat"

        elif self.board.is_insufficient_material():
            status = "Nulle : matériel insuffisant"

        elif self.board.is_check():
            status = "Échec"

        elif self.board.is_game_over():
            status = "Partie terminée : nulle"

        else:
            status = "En cours"

        return {
            "status": status,
            "game_over": self.board.is_game_over(),
            "result": (
                self.board.result()
                if self.board.is_game_over()
                else None
            )
        }
