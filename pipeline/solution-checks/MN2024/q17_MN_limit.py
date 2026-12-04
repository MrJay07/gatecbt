# GATE 2024 MN Q17: lim_{x->0} n sin5x / sin3x = 5n/3 (n = 1 shown)
import math
for x in (1e-2, 1e-4, 1e-6):
    print(x, math.sin(5*x) / math.sin(3*x))
print("5/3 =", 5/3)
