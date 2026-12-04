# GATE 2014 MN Q27 - simply supported beam, triangular load 0 at A to 4 kN/m at B, span 6 m
import math
w, L = 4.0, 6.0
W = 0.5 * w * L
RA = W * (L / 3) / L       # resultant at 2L/3 from A, so lever arm about B is L/3
RB = W - RA
print("total load W =", W, " RA =", RA, " RB =", RB)
# V(x) = RA - w x^2 / (2L)
x0 = math.sqrt(2 * L * RA / w)
print("zero shear at x (m from A) =", round(x0, 4), " (2*sqrt(3) =", round(2 * math.sqrt(3), 4), ")")
print("check V(x0) =", round(RA - w * x0**2 / (2 * L), 10))
print("mistake, measured from B:", round(L - x0, 4))
