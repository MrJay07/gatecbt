# GATE 2018 GA Q4: smallest N with N mod 20 = N mod 42 = N mod 76 = 7
from math import lcm
L = lcm(20, 42, 76)
print("LCM(20,42,76) =", L)
print("smallest N = LCM + 7 =", L + 7)
for n in (3047, 6047, 7987, 63847):
    print(n, [n % k for k in (20, 42, 76)])
print("brute force:", next(n for n in range(8, 10**6) if all(n % k == 7 for k in (20, 42, 76))))
