# GATE 2022 MN Q44 - Binomial: exactly 5 full-occupancy days out of 7, p = 0.8
from math import comb
n, k, p = 7, 5, 0.8
P = comb(n, k) * p**k * (1 - p)**(n - k)
print("C(7,5) = %d, P = %.6f -> %.3f" % (comb(n, k), P, P))
print("without C(7,5): %.4f ; p^5 only: %.4f ; at least 5: %.4f" % (p**k * (1-p)**(n-k), p**k,
      sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(5, 8))))
