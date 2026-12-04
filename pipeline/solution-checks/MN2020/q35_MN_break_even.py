# GATE 2020 MN Q35: break-even with price S = 200 - 10 n^-0.5, cost = 15000 + 100 n
import math
# revenue n*S = 200 n - 10 sqrt(n); set equal to cost: 100 n - 10 u - 15000 = 0, u = sqrt(n)
a, b, c = 100.0, -10.0, -15000.0
u = (-b + math.sqrt(b*b - 4*a*c)) / (2*a)
u2 = (-b - math.sqrt(b*b - 4*a*c)) / (2*a)
n = u*u
print("roots in u:", u, u2)
print("n =", round(n, 5), "->", f"{n:.1f}")
rev = n*(200 - 10*n**-0.5); cost = 15000 + 100*n
print("check revenue =", round(rev, 4), "cost =", round(cost, 4))
print("mistake, price fixed at 200:", 15000/100)
# mistake: S n = 200 n - 10 n^0.5 treated as 200n - 10/sqrt(n)? solve 100n - 10/sqrt(n) = 15000
lo, hi = 1.0, 1000.0
for _ in range(200):
    mid = (lo+hi)/2
    if 100*mid - 10/math.sqrt(mid) - 15000 > 0: hi = mid
    else: lo = mid
print("mistake, revenue 200n - 10 n^-0.5:", f"{lo:.1f}")
