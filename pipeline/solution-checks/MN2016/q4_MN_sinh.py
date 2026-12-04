# GATE 2016 MN Q4: sinh x = (e^x - e^-x)/2
import math
for x in (0.5, 1.0, 2.0):
    e, ei = math.exp(x), math.exp(-x)
    print(f"x={x}: sinh={math.sinh(x):.6f}  A={(e-ei)/4:.6f}  B={(e-ei)/2:.6f}  C={(e+ei)/2:.6f} (cosh)  D={(e+ei)/4:.6f}")
