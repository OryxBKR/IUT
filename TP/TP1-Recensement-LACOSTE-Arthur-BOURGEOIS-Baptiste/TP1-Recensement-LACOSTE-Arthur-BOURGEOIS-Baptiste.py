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
    return donnes[1:]


def moyenne(donnes,departement):
    somme = 0
    l=0
    demande=str(donnes)
    while demande not in ["2008", "2016", "2021", "2023"]:
        demande = input("Veuillez entrer une donnée valide (2008, 2016, 2021 ou 2023) : ")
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
    while str(departement) not in (donnes[i][c] for i in range(len(donnes))):
            departement = str(input("Veuillez entrer un code département (ex: 89) : "))
    for element in donnes:
        if element[c] == str(departement):
            somme += int(element[-1])
            l+=1
    return somme / l if l > 0 else 0


def compare_moyennes(departement):
    moy_2008 = moyenne(2008, departement)
    moy_2016 = moyenne(2016, departement)
    moy_2021 = moyenne(2021, departement)
    moy_2023 = moyenne(2023, departement)
    
    plt.scatter(['2008', '2016', '2021', '2023'], [moy_2008, moy_2016, moy_2021, moy_2023])
    moyennes = [moy_2008, moy_2016, moy_2021, moy_2023]
    plt.yticks(range(int(min(moyennes))-50, int(max(moyennes))+50, 10))
    plt.xlabel("Années")
    plt.ylabel("Moyenne pop totale")
    plt.grid()
    plt.title("Évolution de la population")

    plt.show()

def nombre_de_communes_par_departement_et_maxi(donnes):
    demande=str(donnes)
    while demande not in ["2008", "2016", "2021", "2023"]:
        demande = input("Veuillez entrer une donnée valide (2008, 2016, 2021 ou 2023) : ")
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
    nb={}
    for element in donnes:
        if element[c] not in nb:
            nb[element[c]] = 1
        else:
            nb[element[c]] += 1
            
    max_com = 0
    commune_max = ""
    for element in nb:
        if nb[element] > max_com:
            max_com = nb[element]
            commune_max = element
            
    return nb,commune_max,max_com


def graphique_nombre_de_communes_par_departement(donnes):
    nb,commune_max,max_com = nombre_de_communes_par_departement_et_maxi(donnes)
    plt.bar(nb.keys(), nb.values())
    plt.xlabel("Départements")
    plt.ylabel("Nombre de communes")
    plt.title("Nombre de communes par département")
    plt.xticks(rotation=90)
    plt.grid(axis='y')
    plt.show()


#print(moyenne(2008, "89"))
#print(moyenne(2016))
#print(moyenne(2021))
#print(moyenne(2023))

#print(compare_moyennes(89))

#print(lecture_donnees(do_2021))
nb,co_max,max_com=nombre_de_communes_par_departement_et_maxi(2023)
#print(nb)

graphique_nombre_de_communes_par_departement(2023)
