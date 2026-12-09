

def demander_nombre(question, min, max):
    while True:
        try:
            reponse = int(input(question))
        except ValueError:
            print("Entrez un entier !")
            continue
        if min <= reponse <= max:
            return reponse
        print(f"entrez un nombre compris entre {min} et {max}")
    
print(demander_nombre("ta note : ", 0, 20))