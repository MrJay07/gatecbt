# GATE 2011 MN Q26: P(at least one success in 5 independent tries, p = 1/15)
from math import comb
p, n = 1/15, 5
P = 1 - (1-p)**n
print(f"(14/15)^5 = {(1-p)**n:.5f}; P(at least one) = {P:.4f}")
print(f"exactly one = {comb(n,1)*p*(1-p)**4:.4f}; naive 5/15 = {n*p:.4f}; all five = {p**5:.2e}")
for k in range(0, 6):
    print(f"P(exactly {k}) = {comb(n,k)*p**k*(1-p)**(n-k):.5f}")
