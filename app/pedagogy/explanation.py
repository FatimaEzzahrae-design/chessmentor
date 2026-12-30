
import json


class ExplanationGenerator:

    def __init__(self, llm_agent):
        self.llm = llm_agent

    def generate_explanation(
        self,
        analysis,
        player_level="Débutant"
    ):

        # Préparer les informations fiables de Stockfish
        analysis_data = {
            "position_initiale": analysis["fen_before"],
            "coup_joue": analysis["played_move_san"],
            "piece_deplacee": analysis["piece_moved"],
            "meilleur_coup": analysis["best_move_san"],
            "evaluation_meilleur_coup": analysis["best_score"],
            "evaluation_coup_joue": analysis["played_score"],
            "perte_centipions": analysis["centipawn_loss"],
            "classification": analysis["classification"],
            "variante_principale_stockfish": (
                analysis["principal_variation"]
            ),
            "niveau_joueur": player_level
        }

        prompt = f"""
Tu es un entraîneur d'échecs expérimenté.
Tu accompagnes un joueur pendant sa partie.

Voici les informations fiables de l'analyse :

{json.dumps(analysis_data, ensure_ascii=False, indent=2)}

Ta mission est d'expliquer le coup au joueur de manière
naturelle, courte et pédagogique.

Consignes :

1. Adresse-toi directement au joueur avec "tu".
2. Commence par expliquer simplement la qualité du coup.
3. Compare le coup joué avec le meilleur coup proposé.
4. Explique l'intérêt du meilleur coup uniquement si les
   informations disponibles le permettent.
5. Termine par un conseil concret pour progresser.
6. Adapte ton vocabulaire au niveau du joueur.
7. Utilise un ton bienveillant et encourageant.

Règles de fiabilité :

- Respecte toujours la classification de Stockfish.
- Ne présente jamais les centipions comme une perte
  matérielle réelle.
- Ne mentionne pas les scores numériques ni les FEN.
- La variante principale correspond à la ligne après
  le meilleur coup, pas aux conséquences du coup joué.
- N'invente aucune menace, attaque, combinaison,
  pièce perdue ou conséquence tactique.
- Si les données ne permettent pas d'expliquer
  précisément le problème, reste général et honnête.

Format de réponse :

- 2 à 4 phrases maximum.
- Français naturel et simple.
- Pas de titre.
- Pas de liste.
- Pas de jargon inutile.
- Pas de répétitions.
- Pas de Markdown.

"""

        return self.llm.generate_explanation(prompt)
