# GATE 2024 MN Q27: relative bulk strength = (Q * rho) / (Q_ANFO * rho_ANFO)
Q, rho = 900, 1.2
Qa, rhoa = 950, 0.8
rws = Q / Qa
rbs = Q * rho / (Qa * rhoa)
print(f"RWS = {rws:.4f}; RBS = {rbs:.5f} -> {rbs:.2f}")
print(f"inverted RBS = {1/rbs:.4f}; density ratio only = {rho/rhoa:.2f}")
