# GATE 2017 MN Q46: rank < 3 when det [[1,x,x],[x,1,x],[x,x,1]] = 0; det = (1-x)^2 (1+2x)
from fractions import Fraction as Fr
def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
def A(x): return [[1, x, x], [x, 1, x], [x, x, 1]]
for x in [Fr(1), Fr(-1, 2), Fr(1, 2), Fr(2), Fr(-1, 4), Fr(-3, 4)]:
    print(f"x = {x}: det = {det3(A(x))}, formula (1-x)^2(1+2x) = {(1-x)**2*(1+2*x)}")
