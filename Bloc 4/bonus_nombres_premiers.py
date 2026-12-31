#pas terminer
def est_premier(n):
    i = 1
    while i < n ** 0.5:
        if n % i == 0:
            continue
        break
        return "yep"
    return "f"

print(est_premier(8))
#def compter_premiers(limite):