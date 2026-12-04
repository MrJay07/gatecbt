# GATE 2012 MN Q1: pull (tension) correction for a steel tape
L = 81.15        # measured length, m
P0 = 5.45        # standard pull, N
P = 9.09         # applied pull, N
A = 5e-6         # cross-section, m^2
E = 200e9        # Pa
AE = A * E
Cp = (P - P0) * L / AE
print(f"AE = {AE:.3e} N")
print(f"P - P0 = {P - P0:.2f} N")
print(f"Cp = {Cp:.6e} m = {Cp*1000:.4f} mm")
# per tape length check (30 m tape)
n = L / 30
print(f"per 30 m tape: {(P-P0)*30/AE*1000:.5f} mm x {n:.4f} tapes = {(P-P0)*30/AE*1000*n:.4f} mm")
print("half of it (0.148 distractor):", round(Cp*1000/2, 4), "mm")
print("(P-P0)/2 =", (P-P0)/2)
