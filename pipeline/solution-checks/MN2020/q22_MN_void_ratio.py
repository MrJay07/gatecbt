# GATE 2020 MN Q22: void ratio of a dry cylindrical sample
import math
L, D, M, G = 10.0, 5.0, 350.0, 2.8
V = math.pi / 4 * D**2 * L
Vs = M / G
Vv = V - Vs
e = Vv / Vs
rho_d = M / V
print(f"V = {V:.4f} cm3, Vs = {Vs:.4f} cm3, Vv = {Vv:.4f} cm3, dry density = {rho_d:.5f} g/cm3")
print(f"e = {e:.6f} -> {e:.3f}; check G*rho_w/rho_d - 1 = {G/rho_d - 1:.6f}")
print(f"slip porosity n = Vv/V = {Vv/V:.6f}")
print(f"slip inverted ratio Vs/Vv = {Vs/Vv:.6f}")
print(f"slip using total volume of a 5 cm radius: V = {math.pi*25*L:.4f}, e = {(math.pi*25*L - Vs)/Vs:.6f}")
