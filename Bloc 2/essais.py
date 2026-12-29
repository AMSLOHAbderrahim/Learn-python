n = int(input("Entrez un nombre: "))
if n % 2 == 0:
   print("Le nombre est pair")
else:
   print("Le nombre est impair")
# 17: mineur 18: majeur 19: majeur
age = 19
if age >= 18:
    print("majeur")
else:
    print("mineur")
# la valeur 16 donnent Passable parce que Python lit les tests de haut en bas et s’arrête au premier qui est vrai.
note = 16
if note >= 10:
    print("Passable")
elif note >= 14:
    print("Bien")
else:
    print("Non admis")

c = 73683
if c > 0 and c < 20:
    print("la note est entre 0 et 20")
elif c <= 0 or c >= 20:
    print("la note n'est pas entre 0 et 20")
else:
    print("Entrez une note valide")