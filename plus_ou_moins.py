#il s'agit d'un jeu ou tu dois deviner un nombre choisi au hasard
import random
print("====== Essayez de deviner le nombre ======")
print("\n")

def choisir_nombre():
    guest = random.randint(1,100)
    return guest

def demander_proposition():
    user_guest = int(input("Entrez votre nombre : "))
    return user_guest

def jouer():
    nbre = choisir_nombre()
    while True:
        user = demander_proposition()
        if user > nbre:
            print("plus petit")
            continue
        elif user < nbre:
            print("plus grand")
            continue
        else:
            print("nombre trouvé 🔥🔥🔥")
            break

jouer()
