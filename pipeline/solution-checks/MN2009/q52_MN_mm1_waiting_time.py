# GATE 2009 MN Q52: M/M/1, mean waiting time in queue
lam, mu = 1 / 10, 1 / 6
Wq = lam / (mu * (mu - lam))
W = 1 / (mu - lam)
print("Wq = %.4f min, W (in system) = %.4f min, W - Wq = %.4f" % (Wq, W, W - Wq))
print("Lq = %.4f, L = %.4f" % (lam * Wq, lam * W))
