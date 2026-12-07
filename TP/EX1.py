import csv
from pathlib import Path

csv_path = Path(__file__).resolve().with_name('file_bands2.csv')
with csv_path.open(newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    liste_de_listes = list(reader)

print(liste_de_listes)

