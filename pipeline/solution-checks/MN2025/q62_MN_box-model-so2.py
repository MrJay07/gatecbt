# GATE 2025 MN Q62 - steady-state box model concentration
Qe = 20.0          # kg/s
W = 10e3           # m, airshed width normal to wind
u, Hm = 4.0, 1200.0
C = Qe / (u * W * Hm)       # kg/m3
print("air flushed through box (m3/s) =", u * W * Hm)
print("C (kg/m3) =", C, " = ", round(C * 1e9, 4), "ug/m3")
print("mistake: using area 10 km x 10 km instead of W x H:", round(Qe / (u * W * W) * 1e9, 4), "ug/m3")
