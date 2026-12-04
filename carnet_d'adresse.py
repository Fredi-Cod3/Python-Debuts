contact = {}


while True:
    print("1. ajouter \n2. chercher \n3. supprimer \n4. tout afficher \n5. quitter")
    option = int(input("choisissez une option : "))
    print("\n")

    if option == 1:
        nom = input("Entrez le nom : ")
        contact[nom] = input("Entrez le numéro : ")
        num = contact[nom]
        print(nom, num)

    elif option == 2:
        recherche = input("Entrez le nom du contact que vous cherchez : ")
        if recherche in contact:
            print("Contact trouvé")
            print(recherche, contact[recherche])
        else:
            print("Contact pas trouvé")

    elif option == 3:
        supprimer = input("Entrez le nom du contact que vous voulez supprimer : ")
        if supprimer in contact:
            del contact[supprimer]
            print("Contact supprimé")
        else:
            print("contact indisponible")
    
    elif option == 4:
        print("les contacts sont : ")
        for son_nom,son_numero in contact.items():
            print(son_nom, son_numero)
            print("\n")
    elif option == 5:
        print("Fin")
        break

    else:
        print("Entrez une option correcte")
