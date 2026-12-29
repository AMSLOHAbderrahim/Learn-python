p = int(input("Prix au compteur : "))
h = int(input("Heure (0 à 23) : "))
if p >= 0:
    if h < 24 and h > 0:
        if h < 6 or h >= 20 :
            P = p*1.5
            print(f"À payer : {P} DH")
        else:
            P = p
            print(f"À payer : {P} DH")
    else:
        print("Entrez une heure valide")
else:
    print("Entrez un prix supérieur ou égale a 0")   




