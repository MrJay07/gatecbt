# GATE 2021 MN Q24 - four components in parallel
from math import prod
R = [0.40, 0.60, 0.50, 0.40]
Q = [1 - r for r in R]
print("unreliabilities:", Q, "product =", round(prod(Q), 6))
print("R_system = 1 - prod(1-Ri) = %.3f" % (1 - prod(Q)))
print("mistake (series) = %.3f" % prod(R))
