s = 0
n = int(input("N : "))
while n < 0:
    n = int(input("N : "))
i = 0
while i < n + 1:
    s += i
    i += 1
print(f"Somme : {s}")