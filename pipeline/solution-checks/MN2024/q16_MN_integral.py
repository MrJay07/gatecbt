# GATE 2024 MN Q16: integral of cos x sin^3 x from 0 to pi/4 = [sin^4 x / 4]
import math
exact = (math.sin(math.pi / 4)**4) / 4
n = 100000
h = (math.pi / 4) / n
simpson = sum((1 if i in (0, n) else (4 if i % 2 else 2)) * math.cos(i*h) * math.sin(i*h)**3 for i in range(n + 1)) * h / 3
print(f"exact = {exact:.6f} (1/16 = {1/16:.6f}); Simpson = {simpson:.6f}")
