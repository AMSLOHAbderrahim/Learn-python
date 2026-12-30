n = int(input("Départ : "))
e = 0
s = n
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = (n * 3) + 1
    e += 1
    if n > s :
        s = n

print(e, "étapes")
print("Maximum :", s)
