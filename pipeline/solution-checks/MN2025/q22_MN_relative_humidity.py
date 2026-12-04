# GATE 2025 MN Q22: wet bulb = dry bulb = 30 C -> relative humidity
import math
def psat(t):  # kPa, Tetens/Magnus form
    return 0.6105 * math.exp(17.27 * t / (t + 237.3))
td = tw = 30.0
P = 101.325
pv = psat(tw) - 0.000644 * P * (td - tw)   # psychrometer equation
print(f"psat(30) = {psat(td):.4f} kPa, pv = {pv:.4f} kPa, RH = {100 * pv / psat(td):.1f}%")
# for comparison: wet-bulb temperature that would give 60% RH at 30 C dry bulb
lo, hi = 0.0, 30.0
for _ in range(60):
    mid = (lo + hi) / 2
    rh = 100 * (psat(mid) - 0.000644 * P * (td - mid)) / psat(td)
    lo, hi = (mid, hi) if rh < 60 else (lo, mid)
print(f"RH 60% at 30 C needs wet bulb about {mid:.1f} C (depression {td - mid:.1f} C)")
