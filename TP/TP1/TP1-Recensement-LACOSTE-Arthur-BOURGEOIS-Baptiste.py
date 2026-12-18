import csv
import matplotlib.pyplot as plt

with open('donnees_2008.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2008 = list(r)
    
    
with open('donnees_2016.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    do_2016 = list(r)
    
    
with open('donnees_2021.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f, delimiter=';')
    do_2021 = list(r)
    
    
with open('donnees_2023.csv', newline='', encoding='utf-8') as f:
    r = csv.reader(f, delimiter=';')
    do_2023 = list(r)
    
def lecture_donnees(donnes):
    donnes.pop(0)
    d=[]
    for element in donnes:
        d.append(element)
    return d


def moyenne(donnes):
    somme = 0
    l=0
    demande=str(donnes)
    while demande not in ["2008", "2016", "2021", "2023"]:
        demande = input("Veuillez entrer une donnée valide (2008, 2016, 2021 ou 2023) : ")
    #demande=input("Quelle année voulez-vous ? (2008, 2016, 2021 ou 2023) ")
    if demande == "2008":
        c=2
        donnes = lecture_donnees(do_2008)
    elif demande == "2016":
        c=2
        donnes = lecture_donnees(do_2016)
    elif demande == "2021":
        c=1
        donnes = lecture_donnees(do_2021)
    elif demande == "2023":
        c=2
        donnes = lecture_donnees(do_2023)
    for element in donnes:
        if element[c] == '89':
            somme += int(element[-1])
            l+=1
    return somme / l if l > 0 else 0


def compare_moyennes():
    moy_2008 = moyenne(2008)
    moy_2016 = moyenne(2016)
    moy_2021 = moyenne(2021)
    moy_2023 = moyenne(2023)
    
    plt.scatter(['2008', '2016', '2021', '2023'], [moy_2008, moy_2016, moy_2021, moy_2023])
    moyennes = [moy_2008, moy_2016, moy_2021, moy_2023]
    plt.yticks(range(int(min(moyennes))-50, int(max(moyennes))+50, 10))
    plt.xlabel("Années")
    plt.ylabel("Moyenne pop totale")
    plt.grid()
    plt.title("Évolution de la population")

    plt.show()




print(moyenne(2008))
print(moyenne(2016))
print(moyenne(2021))
print(moyenne(2023))

print(compare_moyennes())

#print(lecture_donnees(do_2021))

