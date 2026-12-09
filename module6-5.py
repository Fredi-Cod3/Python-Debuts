#le programme a pour but de deamnder à un utilisateur de rentrer ses dépenses : date montant catégorie
import json
FICHIER_JSON = "depense.json"

#cette partie recharge les dépenses depuis le fichier JSON si il existe, sinon elle initialise une liste vide
try:
    with open(FICHIER_JSON, 'r', encoding='utf-8') as f:
        depenses = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    depenses = []

#cette fonction sauvegarde les dépenses dans le fichier JSON
def sauvegarder_depense(depense):
    with open(FICHIER_JSON, 'w', encoding='utf-8') as f:
        json.dump(depense, f, ensure_ascii=False, indent=2)


#cette fonction permet d'ajouter une dépense à la liste des dépenses.
#  Elle demande à l'utilisateur de saisir la date, le montant et la catégorie de la dépense,
#  puis elle ajoute cette dépense à la liste et sauvegarde la liste dans le fichier JSON.
def ajouter_depense(depenses):
    nouvelle_depense = {}
    #on demande à l'utilisateur de saisir la date de la dépense, puis on convertit cette date en minuscules pour éviter les problèmes de casse.
    nouvelle_depense['date'] = input("Entrez la date : ").lower()

    #Ensuite, on demande à l'utilisateur de saisir le montant de la dépense et on essaie de le convertir en entier.
    #Si la conversion échoue, on affiche un message d'erreur et on quitte la fonction.
    #Enfin, on sauvegarde la liste des dépenses dans le fichier JSON.
    try:    
        nouvelle_depense['montant'] = int(input("Entrez le montant : "))
    except ValueError:
        print("Entrez un montant !!")
        return

    #Ensuite, on affiche les catégories disponibles et on demande à l'utilisateur de saisir la catégorie de la dépense.
    print("Les catégories disponibles sont : alimentation, transport, logement, loisirs, santé, autres")

    #Si la catégorie saisie n'est pas valide, on affiche un message d'erreur et on quitte la fonction.
    categorie = input("Entrez la catégorie de la dépense : ").lower()
    if categorie not in ["alimentation", "transport", "logement", "loisirs", "santé", "autres"]:
        print("Catégorie invalide. Veuillez choisir parmi les catégories disponibles.")
        return
    else:
        nouvelle_depense['catégorie'] = categorie

    #on affiche ensuite la dépense ajoutée pour confirmation.    
    print(f"Voici les informations de la nouvelle dépense : {nouvelle_depense}")

    #Sinon, on ajoute la catégorie à la dépense et on ajoute cette dépense à la liste des dépenses.
    depenses.append(nouvelle_depense)

    #on ajoute ensuite la dépense à la liste des dépenses et on sauvegarde cette liste dans le fichier JSON.
    sauvegarder_depense(depenses)


while True:
    #propose à l'utilisateur les options disponibles
    print("1 - pour ajouter une dépense\n2 - pour afficher toutes les dépenses\n3 - pour afficher la somme par catégorie\n4 - pour quitter")

    #on vérifie que l'utilisateur a bien saisi un entier pour l'option choisie. Si ce n'est pas le cas, on affiche un message d'erreur et on continue la boucle.
    try:    
        option = int(input("votre option : "))
    except ValueError:
        print("choisissez une option correcte!!")
        continue

    #cette partie appelle la fonction qui demande les informations de la dépense et les ajoute à la liste des dépenses.
    if option == 1:
        ajouter_depense(depenses)

    #cette partie affiche toutes les dépenses enregistrées dans la liste.
    elif option == 2:
        for depense in depenses:
            print(depense)

    #cette partie calcule la somme des dépenses pour une catégorie donnée. 
    # Elle demande à l'utilisateur de saisir le nom de la catégorie, 
    # puis elle parcourt la liste des dépenses et additionne les montants des dépenses correspondant à cette catégorie.
    # Enfin, elle affiche la somme calculée.
    elif option == 3:
        nom_categorie = input("Entrez le nom de la catégorie : ").lower()
        somme = 0
        for depense in depenses:
            if depense['catégorie'] == nom_categorie:
                somme += depense['montant']
        print(f"La somme pour la catégorie {nom_categorie} est : {somme}")

    #cette partie permet à l'utilisateur de quitter le programme en affichant un message de fin.
    elif option == 4:
        print("Fin")
        break

    else:
        print("choisissez une option correcte!!")