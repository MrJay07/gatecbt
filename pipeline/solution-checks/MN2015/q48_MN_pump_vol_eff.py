# GATE 2015 MN Q48: volumetric efficiency of a single-acting reciprocating pump
import math
Qa = 0.018
D, L, N = 0.300, 0.400, 45.0
A = math.pi / 4 * D ** 2
Qth = A * L * N / 60
print("piston area, m2 =", round(A, 6))
print("theoretical discharge, m3/s =", round(Qth, 6))
print("volumetric efficiency, % =", round(Qa / Qth * 100, 4))
print("mistake - double acting:", round(Qa / (2 * Qth) * 100, 4))
print("mistake - slip instead of efficiency:", round((1 - Qa / Qth) * 100, 4))
