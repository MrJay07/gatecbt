# Q30: Kirsch, hydrostatic field p: sr = p(1 - a^2/r^2), st = p(1 + a^2/r^2); st = 2 sr
import math
# 1 + x = 2(1 - x) -> x = 1/3 where x = a^2/r^2
x = 1/3
r_over_a = math.sqrt(1/x)
print(f"a^2/r^2 = {x:.4f}, r/a = {r_over_a:.4f} (sqrt3 = {math.sqrt(3):.4f})")
for name, r in [("a",1),("sqrt2 a",math.sqrt(2)),("sqrt3 a",math.sqrt(3)),("2sqrt3 a",2*math.sqrt(3))]:
    sr = 1 - 1/r**2; st = 1 + 1/r**2
    print(f"r = {name}: sr/p = {sr:.4f}, st/p = {st:.4f}, st/sr = {st/sr if sr else float('inf'):.4f}")
