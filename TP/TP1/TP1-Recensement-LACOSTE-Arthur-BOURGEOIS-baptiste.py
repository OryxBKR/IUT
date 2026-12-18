import csv
from matplotlib.pyplot import bar, show

with open('donnees_2008.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2008 = list(r)
    
    
with open('donnees_2016.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2016 = list(r)
    
    
with open('donnees_2021.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2021 = list(r)
    
    
with open('donnees_2023.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2023 = list(r)
    
def lecture_donnees(donnes):
    donnes.pop(0)
    d=[]
    for element in donnes:
        d.append(element)
    return d

print(lecture_donnees(do_2021))