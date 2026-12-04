# GATE 2013 MN Q28: axial load at failure from lateral strain
import math
d, E, nu, eps_lat = 0.054, 68.97e9, 0.35, 0.01/100
eps_ax = eps_lat / nu
sigma = E * eps_ax
A = math.pi * d**2 / 4
P = sigma * A
print(f"axial strain = {eps_lat}/{nu} = {eps_ax:.6e}")
print(f"stress = {sigma/1e6:.4f} MPa")
print(f"area = {A*1e6:.2f} mm^2")
print(f"P = {P/1e3:.4f} kN")
print(f"wrong: lateral strain used as axial -> {E*eps_lat*A/1e3:.4f} kN")
print(f"wrong: multiply by nu -> {E*eps_lat*nu*A/1e3:.4f} kN")
print(f"wrong: 0.01 taken as strain (not %) -> {E*0.01/nu*A/1e3:.1f} kN")
