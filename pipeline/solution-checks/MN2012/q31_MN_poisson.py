# GATE 2012 MN Q31: Poisson probability of exactly 2 accidents, mean 3
import math
lam = 3
p = lambda k: math.exp(-lam) * lam**k / math.factorial(k)
print(f"P(2) = {p(2):.4f}")
print(f"P(X<=2) = {sum(p(k) for k in range(3)):.4f}, P(X>=2) = {1 - p(0) - p(1):.4f}")
for k in range(6):
    print(f"P({k}) = {p(k):.4f}")
