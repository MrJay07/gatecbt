# GATE 2021 MN Q45 - single-acting ram pump volumetric efficiency
from math import pi
D, L, N, Qa = 0.150, 0.300, 120.0, 10e-3
A = pi * D**2 / 4
Qth = A * L * N / 60
print("A = %.6f m2, Qth = %.6f m3/s = %.4f l/s" % (A, Qth, Qth * 1e3))
print("eta_v = %.1f %%" % (100 * Qa / Qth))
print("mistake (double acting): %.1f %%" % (100 * Qa / (2 * Qth)))
