# GATE 2019 MN Q27: Reynolds number of pipe flow
import math
D = 0.200        # m
Q = 30e-3        # m^3/s
mu = 1e-3        # Pa s
rho = 1000.0     # kg/m^3
A = math.pi * D**2 / 4
V = Q / A
Re = rho * V * D / mu
print(f"A = {A:.6f} m^2, V = {V:.5f} m/s")
print(f"Re = rho V D / mu = {Re:.4e}")
print(f"mistake: radius 0.1 m used instead of diameter: {rho*V*0.1/mu:.4e}")
