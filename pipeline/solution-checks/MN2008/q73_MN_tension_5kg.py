# GATE 2008 MN Q73: tension in the cord holding the hanging 5 kg block
g = 1.0
a = (10 - 5 - 0.2 * 5) / 20 * g
T1 = 5 * (g + a)
T2 = 10 * (g - a)
print(f"a = {a} g; T(5 kg cord) = 5(g + a) = {T1} g")
print(f"check table block: T2 - T1 - mu*5g = {T2 - T1 - 0.2*5} g = 5a = {5*a} g")
print(f"(sign slip 5(g - a) = {5*(g-a)} g)")
