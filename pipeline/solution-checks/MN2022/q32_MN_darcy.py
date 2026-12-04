# GATE 2022 MN Q32: constant-head permeability, k = Q L / (A h)
from decimal import Decimal, ROUND_HALF_UP
A, L, h, Q = 4000.0, 300.0, 600.0, 100.0   # mm2, mm, mm, mm3/min
i = h / L
k = Q / (i * A)
print("hydraulic gradient i =", i)
print("k =", k, "mm/min ->", Decimal(str(k)).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
print("in m/s:", k / 1000 / 60)
print("mistakes: k = Q/A =", Q / A, "; i = L/h ->", Q / ((L / h) * A), "; i = (h+L)/L ->", round(Q / (((h + L) / L) * A), 5))
