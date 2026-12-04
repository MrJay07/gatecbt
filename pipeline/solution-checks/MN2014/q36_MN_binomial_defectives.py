# GATE 2014 MN Q36 - P(at most 2 defectives in 50), p = 0.02
from math import comb, exp
n, p = 50, 0.02
terms = [comb(n, k) * p**k * (1 - p)**(n - k) for k in range(3)]
print("P(0), P(1), P(2) =", [round(t, 5) for t in terms])
print("P(X<=2) binomial =", round(sum(terms), 5))
lam = n * p
pois = exp(-lam) * (1 + lam + lam**2 / 2)
print("Poisson approx (lambda=1) =", round(pois, 5))
print("mistake P(X<2) =", round(terms[0] + terms[1], 5), " P(X=2) =", round(terms[2], 5))
