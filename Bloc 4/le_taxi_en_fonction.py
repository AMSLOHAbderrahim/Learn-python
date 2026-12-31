def prix_course(compteur, heure):
    if compteur >= 0:
        if heure < 24 and heure > 0:
            if heure < 6 or heure >= 20 :
                P = compteur*1.5
                return f"À payer : {P} DH"
            else:
                P = compteur
                return f"À payer : {P} DH"
        else:
            return "Entrez une heure valide"
    else:
        return "Entrez un prix supérieur ou égale a 0"
assert prix_course(10, 19) == "À payer : 10 DH"
assert prix_course(10, 20) == "À payer : 15.0 DH"
assert prix_course(10, 5) == "À payer : 15.0 DH"
print(prix_course(10, 21))

