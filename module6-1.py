#ajouter votre propre fichier .txt dans le dossier pour bien fonctionner


phrase = input("entrez une phrase : ")

#le 'a' permet d'ajouter le texte à la fin dans le fichier .txt
with open('journal.txt', 'a', encoding='utf-8') as f:
    f.write(phrase)

#permet de lire l'intégralité du fichier .txt
with open('journal.txt', 'r', encoding='utf-8') as f:
    contenu = f.read()
    print(contenu)