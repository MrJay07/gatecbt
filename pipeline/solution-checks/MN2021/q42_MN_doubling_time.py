# GATE 2021 MN Q42 - 100 dc/dt - 7c = 0, doubling time
from math import log
k = 7 / 100
Td = log(2) / k
print("k = %.2f per day, doubling time = %.4f days -> %d" % (k, Td, round(Td)))
print("mistake log10: %.2f" % (0.30103 / k))
