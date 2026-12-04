# GATE 2013 MN Q52-53: break-even cut-off grade and fraction of waste (normal grades)
import math
g1, v1, g2, v2 = 64.5, 3200.0, 60.2, 1800.0
slope = (v1 - v2) / (g1 - g2)
gc = g2 - v2 / slope
print(f"Q52: slope = {slope:.4f} Rs/t per %Fe; break-even grade = {gc:.4f} %Fe -> {gc:.1f}")
mu, sd = 62.7, 10.0
for g in (round(gc, 1), gc):
    z = (g - mu) / sd
    phi = 0.5 * (1 + math.erf(z / math.sqrt(2)))
    print(f"Q53: cut-off {g:.4f}: z = {z:.4f}, P(grade < cut-off) = {phi:.5f} -> {100*phi:.2f} %")
# from the printed table: Phi(0.80) = 0.78814
print(f"table: 1 - 0.78814 = {1-0.78814:.5f} -> {100*(1-0.78814):.1f} % waste")
print(f"mistake (ore fraction reported): {100*0.78814:.1f} %")
# net value at the other option grades
for g in (52.2, 54.7, 58.0, 62.2):
    print(f"net value at {g} %Fe = {v2 + slope*(g - g2):.1f} Rs/t")
# cut-off grades that the distractor waste fractions would need
def inv_phi(p):
    lo, hi = -6.0, 6.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if 0.5 * (1 + math.erf(mid / math.sqrt(2))) < p: lo = mid
        else: hi = mid
    return mid
for p in (0.712, 0.288):
    z = inv_phi(p)
    print(f"waste {100*p:.1f} % needs z = {z:.3f}, cut-off = {mu + sd*z:.2f} %Fe")
