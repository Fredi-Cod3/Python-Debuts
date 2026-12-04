#ce programme va se composer des plusieurs fonctions >

def est_pair(n):
    '''vérifie si un nombre est paire ou non'''
    if n % 2 == 0:
        return True
    else:
        return False

def moyenne(notes):
    '''calcule la moyenne d'une liste de notes'''
    return sum(notes) / len(notes)

def mention(moyenne):
    '''donne une moyenne à un individu en fonction de sa moyenne'''
    if moyenne < 10:  
        return "insuffisant"
    elif moyenne >= 10 and moyenne < 12:
        return "passable"
    elif moyenne >= 12 and moyenne < 14:
        return "assez-bien"
    elif moyenne >= 14 and moyenne < 16:
        return "bien"
    elif moyenne >= 16 and moyenne < 18:
        return "très bien"
    elif moyenne > 18:
        return "Excellent"

def inverser(texte):
    '''cette fonction permet d'inverser un mot'''
    list_texte = list(texte)
    texte_inverse =[]
    texte_inverse = list_texte[::-1] #[::-1 permet d'inverser une liste]
    print(texte_inverse)

def est_palindrome(texte):
    '''cette fonction vérifie si un mot est un palindrome'''
    list_texte = list(texte)
    if list_texte == list_texte[::-1]:
        print("Est palindrome")
    else:
        print("Pas palindrome")

def compter_voyelles(texte):
    '''cette fonction a pour rôle de compter le nombre de voyelles d'un texte'''
    list_texte = list(texte)
    voyelles = {'a','e','i','o','u','y'}
    nbre=0
    for i in list_texte:
        if i in voyelles:
            nbre+=1
    print("Il y a au total", nbre, "voyelles")

def convertir(montant, taux):
    '''cette fonction convertit une devise en une autre'''
    nouveau_montant = montant*650+montant*(100+taux)/100
    return nouveau_montant
