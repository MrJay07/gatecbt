# GATE 2007 MN Q82: length of AB from coordinates
import math
NA, EA = 400.5, 620.2
NB, EB = 750.5, 320.5
dN, dE = NB - NA, EB - EA
L = math.hypot(dN, dE)
print("dN = %.1f, dE = %.1f" % (dN, dE))
print("L = %.3f m" % L)
print("|dN| + |dE| = %.1f" % (abs(dN) + abs(dE)))
