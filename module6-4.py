#on va utiliser le json pour sauvegarder les éléments du carnet d'adresse
import json

FICHIER_CONTACTS = "contact.json"

try: 
    with open(FICHIER_CONTACTS, 'r', encoding='utf-8') as f:
        contact = json.load(f)

except FileNotFoundError:
    contact = {}

def sauvegarder_contacts(contact):
    with open(FICHIER_CONTACTS, 'w', encoding='utf-8') as f:
        json.dump(contact, f, ensure_ascii=False, indent=2)

while True:
    print("1. ajouter \n2. chercher \n3. supprimer \n4. tout afficher \n5. quitter")
    try:
        option = int(input("choisissez une option : "))
    except ValueError:
        print("choisissez une option correcte!!")
        continue
    print("\n")

    if option == 1:
        nom = input("Entrez le nom : ").strip()
        try:
            num = int(input("Entrez le numéro : "))
        except ValueError:
            print("entrez un numéro valide")
            continue
        contact[nom] = num
        print(nom, num)
        sauvegarder_contacts(contact)

    elif option == 2:
        recherche = input("Entrez le nom du contact que vous cherchez : ").strip()
        if recherche in contact:
            print("Contact trouvé")
            print(recherche, contact[recherche])
        else:
            print("Contact pas trouvé")

    elif option == 3:
        supprimer = input("Entrez le nom du contact que vous voulez supprimer : ").strip()
        if supprimer in contact:
            del contact[supprimer]
            sauvegarder_contacts(contact)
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

