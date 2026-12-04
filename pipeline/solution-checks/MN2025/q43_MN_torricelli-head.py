# GATE 2025 MN Q43 - constant-head tank outlet (Torricelli), find head H
Q = 400e-6     # m3/s (400 mL/s)
A = 1.0e-4     # m2
g = 10.0
v = Q / A
H = v**2 / (2 * g)
print("v = Q/A =", v, "m/s")
print("H = v^2/2g =", H, "m =", round(H * 100, 2), "cm")
# mistakes
print("using v^2/g:", round(v**2 / g * 100, 2), "cm")
print("using g = 9.81:", round(v**2 / (2 * 9.81) * 100, 2), "cm")
