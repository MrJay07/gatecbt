# GATE 2016 MN Q1: x^2 + y^2 = 1, dy/dx = -x/y ; numerical check on the upper and lower halves
import math
h = 1e-6
for x in (0.3, 0.6, -0.5):
    for sgn in (1, -1):
        y = sgn * math.sqrt(1 - x**2)
        yp = sgn * math.sqrt(1 - (x + h)**2)
        ym = sgn * math.sqrt(1 - (x - h)**2)
        d = (yp - ym) / (2 * h)
        print(f"x={x:+.2f}, y={y:+.4f}: numeric dy/dx = {d:+.5f}, -x/y = {-x/y:+.5f}, x/y = {x/y:+.5f}")
