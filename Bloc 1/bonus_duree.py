t = int(input("Durée en secondes : "))
h = t // 3600
m = (t % (h*3600)) // 60
s = (t % (h * 3600)) - (m * 60)
print(f"{h} h {m} min {s} s")
t = int(input("Durée en secondes : "))
h = t // 3600
m = (t - h * 3600) // 60
s = (t - h * 3600) - (m * 60)
print(f"{h} h {m} min {s} s")