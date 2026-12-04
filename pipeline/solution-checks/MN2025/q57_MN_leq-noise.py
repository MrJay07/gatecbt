# GATE 2025 MN Q57 - energy-equivalent level Leq over 40 min
import math
segs = [(80, 10), (60, 30)]
T = sum(t for _, t in segs)
E = sum(t * 10**(L / 10) for L, t in segs)
Leq = 10 * math.log10(E / T)
print("sum t*10^(L/10) =", E, " / T =", E / T)
print("Leq (dBA) =", round(Leq, 4))
print("mistake arithmetic time-weighted mean:", (80 * 10 + 60 * 30) / 40)
