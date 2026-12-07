#1

import csv
from pathlib import Path
from matplotlib.pyplot import bar, show

csv_path = Path(__file__).resolve().with_name('file_bands2.csv')
with csv_path.open(newline='', encoding='utf-8') as f:
    r = csv.reader(f)
    liste_albums = list(r)
    
    
#2.a
liste_albums.pop(-1)

#b
linkinpark=['Meteora','linkin park','2003',str(len(liste_albums)),'37']
liste_albums.append(linkinpark)

#c

def moy(li_album):

    temps=0
    for album in li_album[1:] : 
        temps+=float(album[-1])

    return temps/(len(li_album)-1)
    


#d

def classement(list_al):
    l_temp=list_al
    list_al=[l_temp.pop(0)]
    for al in range(len(l_temp)):
        for i in range(len(l_temp)):
            if l_temp[al][2] > l_temp[i][2]:
                l_temp[al],l_temp[i]=l_temp[i],l_temp[al]
                l_temp[al][3],l_temp[i][3]=l_temp[i][3],l_temp[al][3]
                
    return list_al+l_temp


#e
def sortie(list_alb):
    l_ranger=classement(list_alb)
    l_ranger.pop(0)
    d={}
    for element in list_alb:
        if element[2] not in d:
            d[element[2]]=1
        else:
            d[element[2]]+=1
    return d
      

#f
def graph(list_alb):
    li=sortie(list_alb)
    valeur_x=[]
    valeur_y=[]
    for anne in range (1969,2006):
        valeur_x.append(anne)
        if str(anne) not in li:
            valeur_y.append(0)
        else:
            valeur_y.append(li[str(anne)])
    print(valeur_y,valeur_x)
    bar(valeur_x,valeur_y)
    show()
    return 
    

#graph(liste_albums)

#print(sortie(liste_albums))

#print(moy(liste_albums))

#print(classement(liste_albums))