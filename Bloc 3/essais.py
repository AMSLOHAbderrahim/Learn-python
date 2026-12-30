# 1. Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.
# la valeur de n et de total à chaque tour:
#n: 1, total: 1
#n: 2, total: 3
#n: 3, total: 6
#total = 0
#for n in range(1, 4):
#   total = total + n
#   print("tour", n, "total", total)

# 2. Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ? Essaie, puis arrête le programme avec Ctrl+C.
# La valeur de n ne va pas augmenter, donc le programme ne va jamais s’arrêter.
#n = 1
#while n <= 3:
#    print("n à la sortie :", n)
# 3. De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.
# Affichage : 1 2 3 5 6 7 8
#n = 0
#while n<= 10:
#    n += 1
#    if n == 4:
#       continue
#    if n == 9:
#       break
#    print(n)
# 4. Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True:
    n = input("Entrez un mot: ")
    if n == "stop":
        break