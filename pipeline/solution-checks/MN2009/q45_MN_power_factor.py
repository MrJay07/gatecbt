# GATE 2009 MN Q45: three-phase power factor
import math
P, V, I = 185e3, 1100.0, 115.0
S = math.sqrt(3) * V * I
print("apparent power = %.1f VA" % S)
print("power factor = %.4f" % (P / S))
print("mistake: single-phase VI -> %.3f" % (P / (V * I)))
print("mistake: 3VI -> %.3f" % (P / (3 * V * I)))
for pf in (0.84, 0.73, 0.64, 0.48):
    print("option pf %.2f -> real power %.1f kW" % (pf, math.sqrt(3) * V * I * pf / 1e3))
