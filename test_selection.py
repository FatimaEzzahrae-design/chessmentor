from app.exercises.dataset_preprocessor import select_exercises

exercises = select_exercises()

print("\n===== RÉSULTAT DE LA SÉLECTION =====")

for level, puzzles in exercises.items():
    print(f"{level} : {len(puzzles)} exercices")

print("\n===== EXEMPLE D'EXERCICE =====")

print(exercises["Avancé"][0])


import json

output_path = "app/exercises/exercise_bank.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(
        exercises,
        file,
        ensure_ascii=False,
        indent=4
    )

print(f"\nBanque d'exercices sauvegardée : {output_path}")
