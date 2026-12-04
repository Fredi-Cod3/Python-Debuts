#Ce code python a pour but d'afficher l'ensemble des lettre d'une phrase ne figurant pas dans python

phrase = input("Entrez votre phrase : ")
all_caracters = list(phrase)
py = {'p', 'y', 't', 'h', 'o', 'n'}
caracters = {'p','y'}
for i in all_caracters:
    if i.isalpha() and i.isalpha()!= " ":
        caracters.add(i)

print(caracters - py)
 