A = input("Article : ")
P = float(input("Prix : "))
Q = int(input("Quantité : "))
R = int(input("Remise en % : "))
print(f"{Q} x {A}")
T = Q*P
print(f"Total   : {T:.2f} DH")
Remise = T * R / 100
print(f"Remise  : {Remise:.2f} DH")
P_final = T - R
print(f"À payer : {P_final:.2f} DH")