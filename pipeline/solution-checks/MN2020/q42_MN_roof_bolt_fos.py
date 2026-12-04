# GATE 2020 MN Q42: suspension (dead-weight) roof bolting, 1 m x 1 m pattern
cap, gamma, h = 100.0, 25.0, 1.75
sx, sy = 1.0, 1.0
W_bolt = sx*sy*h*gamma
FS = cap/W_bolt
print("load per bolt =", W_bolt, "kN; FS =", round(FS, 5), "->", f"{FS:.2f}")
# whole-row check: 3 bolts per 1 m of gallery, span 3 m
Wrow = 3.0*1.0*h*gamma
print("per 1 m of gallery: weight =", Wrow, "kN, bolt capacity =", 3*cap, "kN, FS =", round(3*cap/Wrow, 5))
print("mistake, 2 bolts carrying 3 m span:", f"{2*cap/Wrow:.2f}", "; 4 bolts:", f"{4*cap/Wrow:.2f}")
