
import json
import random


class ExerciseBank:

    def __init__(self, file_path="app/exercises/exercise_bank.json"):

        self.file_path = file_path
        self.exercises = self._load_exercises()

    def _load_exercises(self):

        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def get_exercises_by_level(self, level):

        if level not in self.exercises:
            raise ValueError(f"Niveau inconnu : {level}")

        return self.exercises[level]

    def get_random_exercise(self, level):

        exercises = self.get_exercises_by_level(level)

        return random.choice(exercises)

    def get_exercises_by_theme(self, level, theme):

        exercises = self.get_exercises_by_level(level)

        return [
            exercise
            for exercise in exercises
            if theme in exercise["themes"]
        ]
