
from app.exercises.exercise_bank import ExerciseBank

bank = ExerciseBank()

# 1. Récupérer les exercices débutants
beginner_exercises = bank.get_exercises_by_level("Débutant")

print("Nombre d'exercices débutants :", len(beginner_exercises))

# 2. Sélectionner un exercice aléatoire
exercise = bank.get_random_exercise("Avancé")

print("\n===== EXERCICE ALÉATOIRE =====")
print(exercise)

# 3. Filtrer par thème
hanging_exercises = bank.get_exercises_by_theme(
    "Avancé",
    "hangingPiece"
)

print("\nNombre d'exercices hangingPiece :", len(hanging_exercises))
