import csv

with open('file_bands2.csv', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    liste_de_listes = list(reader)

print(liste_de_listes)

