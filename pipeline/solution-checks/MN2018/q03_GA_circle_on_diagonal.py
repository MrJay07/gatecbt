# GATE 2018 GA Q3: square of area d; circle with the square's diagonal as diameter
import math
for d in (1.0, 4.0, 9.0):
    side = math.sqrt(d)
    diag = side * math.sqrt(2)
    area_circle = math.pi * (diag / 2) ** 2
    print(f"d={d}: side={side:.4f}, diagonal={diag:.4f}, circle area={area_circle:.4f}, pi*d/2={math.pi*d/2:.4f}, pi*d={math.pi*d:.4f}")
