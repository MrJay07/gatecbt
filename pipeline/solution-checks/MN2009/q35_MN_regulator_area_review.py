"""MN2009 Q35 review: regulator area with A = 1.2 Q / sqrt(p) (SI orifice rule, Cc = 0.65, rho = 1.2),
and the regulator drop each printed option would imply."""
import math
RA, RB, QA, QB = 0.5, 0.8, 15.0, 10.0
pA, pB = RA * QA**2, RB * QB**2
dp = pA - pB
print(f"pA = {pA:.2f} Pa, pB = {pB:.2f} Pa, regulator drop = {dp:.2f} Pa")
print(f"A = 1.2 Q / sqrt(dp) = {1.2 * QB / math.sqrt(dp):.4f} m2")
print(f"A = Q / (0.65 sqrt(2 dp / 1.2)) = {QB / (0.65 * math.sqrt(2 * dp / 1.2)):.4f} m2")
for opt, area in (("A", 2.10), ("B", 1.30), ("C", 1.20), ("D", 1.13)):
    implied = (1.2 * QB / area) ** 2
    print(f"option {opt} {area:.2f} m2 -> implied regulator drop {implied:6.1f} Pa")
print(f"drop = pA (112.5) -> {1.2 * QB / math.sqrt(pA):.3f} m2; drop = pB (80) -> {1.2 * QB / math.sqrt(pB):.3f} m2")
print(f"no orifice contraction (Cc = 1): {QB / math.sqrt(2 * dp / 1.2):.3f} m2")
