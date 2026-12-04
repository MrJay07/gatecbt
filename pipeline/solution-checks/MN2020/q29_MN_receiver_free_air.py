# GATE 2020 MN Q29: free air delivered by a receiver, isothermal (pV = const for the mass withdrawn)
V, p1, p2, pa = 0.5, 900.0, 700.0, 100.0
Vfree = V * (p1 - p2) / pa
print("free air delivered =", Vfree, "m3")
print("free air in full receiver:", V*p1/pa, "; left at end:", V*p2/pa)
print("0.5*700/900 =", round(V*p2/p1, 3), "; 0.5*900/700 =", round(V*p1/p2, 3))
