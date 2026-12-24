import csv
from pathlib import Path

# Chemin du fichier CSV
input_file = Path("data/raw.csv")

# Vérifier que le fichier existe
if not input_file.exists():
    raise FileNotFoundError("Le fichier data/raw.csv est introuvable.")

# Lire et vérifier les données
with open(input_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        raise ValueError("Le fichier CSV ne contient aucune colonne.")

    rows = list(reader)

    if len(rows) == 0:
        raise ValueError("Le fichier CSV ne contient aucune donnée.")

    print("Validation réussie !")
    print(f"Nombre de colonnes : {len(reader.fieldnames)}")
    print(f"Nombre de lignes : {len(rows)}")

# Créer le fichier qui indique que la validation est terminée
output_file = Path("data/validated.flag")
output_file.write_text("Validation réussie\n", encoding="utf-8")

print("Fichier data/validated.flag créé.")
