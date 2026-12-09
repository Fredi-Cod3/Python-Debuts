#je dois dans ce code je dois compter le nombre de lignes et de mots d'un texte que je veux

i=0
m=0

with open('notes.txt', 'r', encoding='utf-8') as f:
    for lignes in f:
        i += 1
        for mot in lignes:
            if mot == ' ':
                m+=1
    print("il y a :", i , "lignes")
    print("le texte contient :",m+1, "mots")