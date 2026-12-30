import pandas as pd

DATASET_PATH = (
    r"C:\Users\afras\Downloads\lichess_db_puzzle.csv"
    r"\lichess_db_puzzle.csv"
)

# Lire les 5 premières lignes
df = pd.read_csv(DATASET_PATH, nrows=5)

print("===== COLONNES =====")
print(df.columns.tolist())

print("\n===== APERÇU DE LA DATASET =====")
print(df.to_string(index=False))

print("\n===== TYPES DES COLONNES =====")
print(df.dtypes)