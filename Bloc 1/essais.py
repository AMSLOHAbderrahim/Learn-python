#1. Quel est le type de 12, de "12" et de 12.5 ? Réponds d’abord, puis vérifie avec type().
# 12 : int ; "12" : str ; 12.5 : float
print(type(12))
print(type("12"))
print(type(12.5))
#2. Demande un nombre et affiche son double. Fais-le d’abord sans int(). Que se passe-t-il ?
# sans int() le nombre va étre répéter 2 foit exmple : 5 il va donner 55
a = int(input("Donner un nombre "))
print(a*2)
# a vaut 1 et b vaut 2. Échange leurs valeurs. Explique d’abord à voix haute, puis écris le code.
# Donner la valeur de "a" à une autre variable par exemple "c" puis la valeur de "b" dans "a" et enfin la valeur de "c" dans "b"
a = 1
b = 2
c = 0
c = a 
a = b
b = c
print(a, b)
