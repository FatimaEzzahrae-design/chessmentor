
import json

FILE_PATH = "app/exercises/exercise_bank.json"

with open(FILE_PATH, "r", encoding="utf-8") as file:
    exercises = json.load(file)

print("===== VÉRIFICATION DE LA BANQUE =====")

for level, puzzles in exercises.items():
    print(f"{level} : {len(puzzles)} exercices")

print("\n===== PREMIER EXERCICE AVANCÉ =====")
print(json.dumps(
    exercises["Avancé"][0],
    ensure_ascii=False,
    indent=4
))

# Vérifier la conservation de l'identifiant
assert exercises["Avancé"][0]["id"] == "00008"

print("\nBanque JSON vérifiée avec succès !")
