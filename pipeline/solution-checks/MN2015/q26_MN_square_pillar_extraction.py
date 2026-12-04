# GATE 2015 MN Q26: square pillars, 30% extraction in development, gallery width 5 m
import math
e, w = 0.30, 5.0
r = math.sqrt(1 - e)        # a/(a+w)
a = w * r / (1 - r)
print(f"sqrt(1-e) = {r:.6f}")
print(f"pillar side a = {a:.4f} m, centre distance = {a + w:.4f} m")
print(f"check extraction = {1 - a**2/(a + w)**2:.6f}")
r2 = math.sqrt(e)
print(f"mistake (sqrt(e) used for a/(a+w)): a = {w*r2/(1-r2):.4f} m")
print(f"mistake (linear 1-e = a/(a+w)): a = {w*(1-e)/e:.4f} m")
