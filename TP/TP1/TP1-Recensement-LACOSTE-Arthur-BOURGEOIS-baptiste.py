import csv
from matplotlib.pyplot import bar, show

with open('file_bands2.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    liste_albums = list(r)