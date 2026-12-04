"""MN2009 Q52 review: waiting time measures for M/M/1, lambda = 1/10, mu = 1/6 per min."""
lam, mu = 1 / 10, 1 / 6
rho = lam / mu
Wq = lam / (mu * (mu - lam))
W = 1 / (mu - lam)
Wq_given_wait = Wq / rho       # mean wait of those who find the counter busy
print(f"Wq (waiting for his turn) = {Wq:.4f} min  option A")
print(f"W (in system, wait + service) = {W:.4f} min  option C, the key")
print(f"mean wait of workmen who have to wait = Wq / P(wait) = {Wq_given_wait:.4f} min (= 1/(mu-lam))")
print(f"check W - 1/mu = {W - 1 / mu:.4f}")
