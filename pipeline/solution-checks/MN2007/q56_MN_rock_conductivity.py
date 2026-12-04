# Q56: divided-bar: flux from brass gradient, then k_rock
kb, S = 90.0, 40.0   # W/m C, microvolt per C
V0, V1, V2 = 2000.0, 1920.0, 1520.0
Lb, Lr = 0.10, 0.01
dTb = (V0 - V1)/S
dTr = (V1 - V2)/S
q = kb*dTb/Lb
kr = q*Lr/dTr
print(f"dT brass = {dTb:.2f} C over {Lb} m, dT rock = {dTr:.2f} C over {Lr} m")
print(f"q = {q:.1f} W/m2, k_rock = {kr:.3f} W/m C")
