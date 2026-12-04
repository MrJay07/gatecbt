# GATE 2014 MN Q47 - critical booster pressure (flow in the unboosted split B becomes zero)
import math
RA, RB, Rs, pf = 0.35, 0.05, 0.4, 1000.0
# before the booster
Rp = 1 / (1 / math.sqrt(RA) + 1 / math.sqrt(RB))**2
Q = math.sqrt(pf / (Rs + Rp)); pj = Rp * Q**2
print("before: Rp =", round(Rp, 6), " Q =", round(Q, 3), " QA =", round(math.sqrt(pj / RA), 3), " QB =", round(math.sqrt(pj / RB), 3), " split pressure =", round(pj, 3))
# critical: QB = 0 -> no pressure difference across the splits
Qc = math.sqrt(pf / Rs)
pb = RA * Qc**2 - 0.0
print("critical: Q = QA =", round(Qc, 4), " booster pressure =", round(pb, 3))
print("check loop: 1000 + pb =", pf + pb, " (Rs+RA) Q^2 =", (Rs + RA) * Qc**2)
print("mistake, RA x original total Q^2 =", round(RA * Q**2, 2), "; pre-booster split pressure =", round(pj, 2))
