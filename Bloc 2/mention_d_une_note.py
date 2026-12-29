a = float(input("Note sur 20 : "))
if a < 10 and a >= 0:
    print("Non admis")
elif a < 12 and a >= 10:
    print("Passable")
elif a < 14 and a >= 12:
    print("Assez bien")
elif a < 16 and a >= 14:
    print("Bien")
elif a <= 20 and a >= 16:
    print("Très bien")
else:
    print("Note invalide")
