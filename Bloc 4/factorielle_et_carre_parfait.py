def factorielle(n):
    s = 1
    for n in range(1, n + 1):
        s *= n
    return s
def est_carre_parfait(nombre):
    if (nombre ** 0.5) % 1 == 0:
        return True
    else:
        return False
print(factorielle(0))
print(est_carre_parfait(0))
