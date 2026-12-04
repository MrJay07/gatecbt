# GATE 2019 MN Q50: damage parameter from unloading modulus E(1-D)
E = 20000.0                 # MPa
sA, eA = 50.0, 0.015        # point A
ep = 0.005                  # plastic strain
E_d = sA / (eA - ep)
D = 1 - E_d / E
print(f"unloading slope = 50/(0.015-0.005) = {E_d:.1f} MPa")
print(f"1 - D = {E_d/E:.4f} ; D = {D:.4f} -> {D:.2f}")
print(f"mistake: secant 50/0.015 = {sA/eA:.1f} MPa -> D = {1 - sA/eA/E:.4f}")
