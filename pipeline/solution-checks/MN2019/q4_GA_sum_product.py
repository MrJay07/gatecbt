# GATE 2019 GA Q4: two integers with sum 26 and product 165
import math
s, p = 26, 165
d = math.sqrt(s**2 - 4*p)     # (x-y)^2 = (x+y)^2 - 4xy
x, y = (s + d) / 2, (s - d) / 2
print(f"(x-y)^2 = {s**2} - {4*p} = {s**2-4*p}; x-y = {d}; integers = {x}, {y}; check product {x*y}")
# product implied by each option difference d: xy = (s^2 - d^2)/4
for opt, dd in zip("ABCD", [2, 3, 4, 6]):
    print(f"({opt}) difference {dd}: product would be {(s**2 - dd**2)/4}")
