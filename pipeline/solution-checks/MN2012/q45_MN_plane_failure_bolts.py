# GATE 2012 MN Q45: plane failure, bolts perpendicular to the sliding plane
import math
A_blk, gam, c, phi, H, psi, T = 37.45, 25.0, 20.0, 40.0, 20.0, 70.0, 300.0
W = A_blk * gam
Lp = H / math.sin(math.radians(psi))
N0 = W * math.cos(math.radians(psi)); S = W * math.sin(math.radians(psi))
FS = (c * Lp + (N0 + T) * math.tan(math.radians(phi))) / S
FS0 = (c * Lp + N0 * math.tan(math.radians(phi))) / S
print("W =", W, "kN/m; AC =", round(Lp, 3), "m; W cos =", round(N0, 3), "; W sin =", round(S, 3))
print("cA =", round(c * Lp, 3))
print("FS with bolts =", round(FS, 4), "; FS without bolts =", round(FS0, 4))
print("check area: 0.5 H^2 (cot70 - cot80) =", round(0.5 * H**2 * (1/math.tan(math.radians(70)) - 1/math.tan(math.radians(80))), 3))
