# GATE 2011 MN Q9: failure load of a 54 mm core, E = 68.97 GPa, failure strain 0.1 %
from math import pi
d, E, eps = 0.054, 68.97e9, 0.001
sigma = E*eps
A = pi*d**2/4
F = sigma*A
print(f"sigma = {sigma/1e6:.2f} MPa, A = {A:.6e} m^2, F = {F:.1f} N = {F/1000:.2f} kN")
print(f"mistake: strain 0.1 instead of 0.001 -> {E*0.1*A/1000:.0f} kN ; radius used as diameter -> {sigma*pi*(d/2)**2/4/1000:.2f} kN")
