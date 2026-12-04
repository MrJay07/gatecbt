# GATE 2012 MN Q3: integral_0^1 asin(cos x) dx
import math
n = 200000
h = 1 / n
s = sum(math.asin(math.cos((i + 0.5) * h)) for i in range(n)) * h   # midpoint rule
print(f"numerical integral = {s:.6f}")
for lab, v in (("A (pi-1)/2", (math.pi-1)/2), ("B (pi+1)/2", (math.pi+1)/2),
               ("C (2pi+1)/2", (2*math.pi+1)/2), ("D (2pi-1)/2", (2*math.pi-1)/2)):
    print(f"{lab} = {v:.6f}")
print("check asin(cos x) = pi/2 - x at x=0.3:", math.asin(math.cos(0.3)), math.pi/2 - 0.3)
