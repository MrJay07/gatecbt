# GATE 2007 MN Q9: input power of a 3-phase motor, P = sqrt(3) V_L I_L pf
import math
V, I, pf = 3300.0, 95.0, 0.85
P = math.sqrt(3) * V * I * pf / 1000
S = math.sqrt(3) * V * I / 1000
print(f"P = {P:.2f} kW")
print(f"apparent power S = {S:.2f} kVA")
print(f"single-phase formula V*I*pf = {V*I*pf/1000:.2f} kW")
print(f"3*V*I*pf = {3*V*I*pf/1000:.2f} kW")
