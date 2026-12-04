# GATE 2008 MN Q13: two identical fans in parallel -> quantities add at the same pressure
import math
def p_single(Q):                 # quarter-ellipse read from the figure: p(0)=1, Q(p=0)=1
    return math.sqrt(max(0.0, 1 - Q**2))
def p_parallel(Q):               # each fan delivers Q/2 at the common pressure
    return p_single(Q / 2)
def p_series(Q):                 # pressures add at the same quantity
    return 2 * p_single(Q)
for Q in [0, 0.5, 1.0, 1.5, 2.0]:
    print(f"Q={Q:.1f}: single p={p_single(Q):.3f}  parallel p={p_parallel(Q):.3f}  series p={p_series(Q):.3f}")
print("parallel: shut-off pressure", p_parallel(0), " free-delivery quantity 2.0 (p=", p_parallel(2.0), ")")
