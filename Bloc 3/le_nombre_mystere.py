n = 0
i = 0
while n != 37:
    n = int(input("Ton nombre : "))
    if n > 37:
        print("Trop grand")
    if n < 37:
        print("Trop petit")
    i += 1    
print(f"Bravo, trouvé en {i} essais")
