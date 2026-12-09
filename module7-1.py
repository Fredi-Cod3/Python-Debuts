#je dois utiliser la bibliothèque math pour faire des calculs
import math

r = int(input("Entrez le rayon du cercle : "))
print(f"La surface du cercle est : {math.pi * r**2}")

a = int(input("entrez la longueur du premier coté du triangle : "))
b = int(input("entrez la longueur du deuxième coté du triangle : "))
print(f"L'hypothénuse du triangle est : {math.sqrt(a**2 + b**2)}")