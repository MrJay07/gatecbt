# GATE 2011 MN Q54 - axial load in a 22 mm bolt at 193.35 MPa
import math
d, s = 22.0, 193.35
A = math.pi * d**2 / 4
P = s * A / 1000
print("A =", round(A, 4), "mm2;  P = sigma*A =", round(P, 4), "kN")
print("wrong: pi d^2 (d as radius) ->", round(s * math.pi * d**2 / 1000, 3), "; 2x ->", round(2 * P, 3))
