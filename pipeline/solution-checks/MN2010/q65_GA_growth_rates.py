# GATE 2010 GA Q65: compare n^100, 1.2^n, 2^(n/2), 3^(n/3) as n -> infinity
import math
print("bases of the exponentials: 1.2,", round(2 ** 0.5, 4), round(3 ** (1 / 3), 4))
for n in (1000, 5000, 10000):
    logs = {"f1": 100 * math.log(n), "f2": n * math.log(1.2), "f3": n / 2 * math.log(2), "f4": n / 3 * math.log(3)}
    print(n, {k: round(v, 1) for k, v in logs.items()}, "largest:", max(logs, key=logs.get))
