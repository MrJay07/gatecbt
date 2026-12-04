# GATE 2011 MN Q44 - face length for minimum cost
import math
L = math.sqrt(1562.5 / 0.1)
C = lambda x: 0.1 * x + 1562.5 / x + 300
print("L* =", L, " C(L*) =", C(L), " C''>0:", 2 * 1562.5 / L**3 > 0)
for x in (40, 125, 156, 300):
    print(x, round(C(x), 3))
print("d2C/dL2 at 125 =", 2 * 1562.5 / 125**3)
