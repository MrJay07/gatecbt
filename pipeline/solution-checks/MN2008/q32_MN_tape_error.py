# GATE 2008 MN Q32: accumulation of random (compensating) tape error
import math
L_tape, e, L = 30.0, 0.005, 1500.0
n = L / L_tape
print("tape lengths n =", n)
print("random error  = +/- %.5f m" % (e * math.sqrt(n)))
print("if cumulative = +/- %.5f m" % (e * n))
