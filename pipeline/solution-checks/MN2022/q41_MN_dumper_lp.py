# GATE 2022 MN Q41 - LP for dumper fleet (min operating cost)
from itertools import product
cap = (3.0, 4.0); ton = (40 * 20, 50 * 20); opc = (300.0, 200.0)
def feas(x1, x2):
    return cap[0]*x1 + cap[1]*x2 <= 120 + 1e-9 and ton[0]*x1 + ton[1]*x2 >= 31000 - 1e-9
def cost(x1, x2):
    return opc[0]*ton[0]*x1 + opc[1]*ton[1]*x2   # Rs per day
for name, (x1, x2) in {"A": (20, 15), "B": (0, 30), "C": (0, 31), "D": (40, 0)}.items():
    print(name, (x1, x2), "capital=%.0f" % (cap[0]*x1 + cap[1]*x2), "tonnes=%d" % (ton[0]*x1 + ton[1]*x2),
          "feasible=%s" % feas(x1, x2), "cost/day=Rs %.0f" % cost(x1, x2))
best = min(((cost(a, b), a, b) for a, b in product(range(41), range(31)) if feas(a, b)))
print("integer optimum: cost Rs %.0f at x1=%d, x2=%d" % best)
# LP corner: intersection of the two constraints
import numpy as np
x = np.linalg.solve([[3, 4], [800, 1000]], [120, 31000])
print("corner point:", x)
