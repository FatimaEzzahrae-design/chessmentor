
import pandas as pd

TACTICAL_THEMES = {
    "fork",
    "pin",
    "skewer",
    "hangingPiece",
    "discoveredAttack",
    "mateIn1",
    "mateIn2",
    "mateIn3"
}

DATASET_PATH = (
    r"C:\Users\afras\Downloads\lichess_db_puzzle.csv"
    r"\lichess_db_puzzle.csv"
)

TARGET_COUNTS = {
    "Débutant": 30,
    "Intermédiaire": 40,
    "Avancé": 30
}

CHUNK_SIZE = 10000

def has_tactical_theme(themes):

    if pd.isna(themes):
        return False

    puzzle_themes = set(themes.split())

    return bool(puzzle_themes & TACTICAL_THEMES)


def get_difficulty(rating):

    if rating < 1200:
        return "Débutant"

    elif rating <= 1800:
        return "Intermédiaire"

    else:
        return "Avancé"


def is_valid_puzzle(fen, moves):

    import chess

    try:
        board = chess.Board(fen)

        move_list = moves.split()

        if len(move_list) < 2:
            return False

        # Jouer le coup de préparation
        setup_move = chess.Move.from_uci(move_list[0])

        if setup_move not in board.legal_moves:
            return False

        board.push(setup_move)

        # Vérifier toute la solution
        for move_uci in move_list[1:]:

            move = chess.Move.from_uci(move_uci)

            if move not in board.legal_moves:
                return False

            board.push(move)

        return True

    except (ValueError, IndexError):
        return False



def select_exercises():

    selected = {
        "Débutant": [],
        "Intermédiaire": [],
        "Avancé": []
    }

    columns = [
        "PuzzleId",
        "FEN",
        "Moves",
        "Rating",
        "Themes"
    ]

    print("Début de la sélection des exercices...")

    for chunk in pd.read_csv(
        DATASET_PATH,
        usecols=columns,
        chunksize=CHUNK_SIZE,
        dtype={"PuzzleId": str}
    ):

        for _, row in chunk.iterrows():

            difficulty = get_difficulty(row["Rating"])

            # Vérifier si le niveau a atteint son objectif
            if len(selected[difficulty]) >= TARGET_COUNTS[difficulty]:
                continue

            # Vérifier la présence d'un thème tactique
            if not has_tactical_theme(row["Themes"]):
                continue

            # Vérifier la validité de l'exercice
            if not is_valid_puzzle(row["FEN"], row["Moves"]):
                continue

            # Reconstruire la position présentée au joueur
            import chess

            board = chess.Board(row["FEN"])
            moves = row["Moves"].split()

            # Le premier coup est joué par l'adversaire
            board.push_uci(moves[0])

            # Conserver uniquement les thèmes tactiques sélectionnés
            puzzle_themes = [
                theme
                for theme in row["Themes"].split()
                if theme in TACTICAL_THEMES
            ]

            # Construire l'exercice final
            exercise = {
                "id": str(row["PuzzleId"]),
                "fen": board.fen(),
                "solution": moves[1:],
                "rating": int(row["Rating"]),
                "themes": puzzle_themes,
                "difficulty": difficulty
            }

            selected[difficulty].append(exercise)

        if all(
            len(selected[level]) >= TARGET_COUNTS[level]
            for level in TARGET_COUNTS
        ):
            break

    print("\nSélection terminée :")

    for level, exercises in selected.items():
        print(f"{level} : {len(exercises)} exercices")

    return selected

