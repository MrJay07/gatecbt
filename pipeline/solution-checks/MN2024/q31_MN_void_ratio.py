# GATE 2024 MN Q31: e = Vv/Vs, solids volume unchanged on consolidation
V1, e1, V2 = 1000.0, 1.0, 800.0
Vs = V1 / (1 + e1)
e2 = (V2 - Vs) / Vs
print(f"Vs = {Vs}, Vv1 = {V1 - Vs}, Vv2 = {V2 - Vs}")
print(f"e2 = {e2:.4f} -> {e2:.2f}")
print(f"porosity n2 = {(V2-Vs)/V2:.4f}; e1*V2/V1 = {e1*V2/V1:.2f}")
