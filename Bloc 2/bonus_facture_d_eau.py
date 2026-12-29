a = int(input("Volume en m³ : "))
if a <= 6 and a > 0:
    print(f"À payer : {a*2} DH")
elif a <= 14:
    b = a - 6
    print(f"À payer : {6*2 + b*5} DH")
else:
    b = a - 6
    c = b - 14
    print(f"À payer : {6*2 + 14*5 + c} DH")