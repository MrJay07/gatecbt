# GATE 2021 MN Q41 - Gaussian plume, ground-level source and receptor on axis
from math import pi
Q, u, sy, sz = 25.0, 5.0, 150.0, 200.0    # g/s, m/s, m, m
C = Q / (pi * u * sy * sz)                # g/m3 (with ground reflection, H = 0)
print("C = %.6e g/m3 = %.2f ug/m3" % (C, C * 1e6))
print("mistake (no reflection, 2 pi): %.2f ug/m3" % (C * 1e6 / 2))
