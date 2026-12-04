"""MN2009 Q51 review: M/M/1, lambda = 1/10 per min, mu = 1/6 per min."""
lam, mu = 1 / 10, 1 / 6
rho = lam / mu
P = [(1 - rho) * rho**k for k in range(200)]
print(f"rho = {rho:.4f}")
print(f"P(n>1) = 1 - P0 - P1 = {1 - P[0] - P[1]:.4f}  (= rho^2 = {rho**2:.4f})  option B")
print(f"P(n>=1) = {1 - P[0]:.4f} (= rho, counter busy / arrival must wait)  option D, the key")
print(f"P(n=1) = {P[1]:.4f}  option A;  P0 = {P[0]:.4f}  option C")
