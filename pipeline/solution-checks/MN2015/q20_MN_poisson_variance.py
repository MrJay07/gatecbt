# GATE 2015 MN Q20: binomial variance np(1-p) with np = lambda fixed, n -> infinity
lam = 3.0
for n in (10, 100, 1000, 10**6):
    p = lam / n
    print(f"n={n:>7}  p={p:.6f}  np(1-p)={n*p*(1-p):.6f}  n*lam={n*lam:.1f}  p*lam={p*lam:.6f}")
print("limit = lambda =", lam)
