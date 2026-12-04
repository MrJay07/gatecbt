# GATE 2012 MN Q33: winder motor power, T = 1450 - 3.2*omega, N = 1450 rpm
import math
N = 1450.0
w = 2 * math.pi * N / 60
T = 1450 - 3.2 * w
P = T * w / 1000
print("omega =", round(w, 4), "rad/s")
print("T =", round(T, 3), "N m")
print("P = T*omega =", round(P, 3), "kW")
print("mistake: omega taken as 1450 rad/s -> T =", 1450 - 3.2 * 1450, "(negative)")
print("mistake: power from T at omega=0 (1450 N m):", round(1450 * w / 1000, 2), "kW")
