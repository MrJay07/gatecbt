# GATE 2014 MN Q42 - power for a direct rope haulage (data as printed)
import math
g = 9.81
n, cap, tare = 8, 1000.0, 500.0
L, w = 500.0, 1.5
v = 9 * 1000 / 3600
mu_t, mu_r = 1 / 60, 1 / 10
W = n * (cap + tare)
R = w * L
for name, s, c in [("1 in 6 as sin", 1 / 6, math.sqrt(35) / 6), ("1 in 6 as tan", math.sin(math.atan(1/6)), math.cos(math.atan(1/6))), ("sin 1/6, cos ~ 1", 1/6, 1.0)]:
    Ft = W * (s + mu_t * c); Fr = R * (s + mu_r * c)
    F = (Ft + Fr) * g
    print(name, ": tubs", round(Ft, 2), "kgf  rope", round(Fr, 2), "kgf  pull", round(F, 1), "N  power", round(F * v / 1000, 3), "kW")
print("v (m/s) =", v, " gross load (kg) =", W, " rope (kg) =", R)
P_vert = (W + R) * g * v / 1000
print("upper bound: lifting the whole load vertically at 2.5 m/s =", round(P_vert, 2), "kW")
print("pull needed for 345.5 kW at 2.5 m/s =", round(345.5e3 / v / g, 1), "kgf vs total weight", W + R, "kg")
for lab, P in [("A", 345.5), ("B", 348.6), ("C", 350.1), ("D", 365.5)]:
    print("option", lab, P, "kW needs a pull of", round(P * 1000 / v / g, 1), "kgf at 2.5 m/s")
fr_all = (W / 60 + R / 10) * g * v / 1000
print("all friction at cos = 1 adds", round(fr_all, 3), "kW; ceiling =", round(P_vert + fr_all, 2), "kW")
