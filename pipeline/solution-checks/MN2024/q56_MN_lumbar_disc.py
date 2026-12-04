# GATE 2024 MN Q56: lumbar disc reaction (moments about L)
import math
W = 600.0; Wb = 0.5 * W; Wo = 100.0
dA, dO, dE = 0.25, 0.40, 0.05     # m (horizontal arms of the weights; perpendicular arm of FE)
FE = (Wb * dA + Wo * dO) / dE
th = math.radians(35)              # x-axis (spine) is 35 deg from vertical
FEx = -FE * math.sin(th); FEy = -FE * math.cos(th)   # FE acts along -x (down and back)
Rx = -FEx
Ry = -(FEy - Wb - Wo)
R = math.hypot(Rx, Ry)
print(f"FE = ({Wb}*{dA} + {Wo}*{dO})/{dE} = {FE:.4f} N")
print(f"FE horizontal = {FE*math.sin(th):.4f} N, vertical = {FE*math.cos(th):.4f} N")
print(f"reaction: horizontal {Rx:.4f} N, vertical {Ry:.4f} N")
print(f"|R| = {R:.4f} N -> {R:.2f}")
# check in the body axes
Rxp = FE + (Wb + Wo) * math.cos(th); Ryp = (Wb + Wo) * math.sin(th)
print(f"body axes check: Rx' = {Rxp:.4f}, Ry' = {Ryp:.4f}, |R| = {math.hypot(Rxp, Ryp):.4f}")
print(f"mistake: FE + 400 added as scalars = {FE + Wb + Wo:.2f}; FE alone = {FE:.2f}")
