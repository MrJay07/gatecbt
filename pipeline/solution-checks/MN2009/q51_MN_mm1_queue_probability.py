# GATE 2009 MN Q51: M/M/1, P(more than one workman in system)
lam, mu = 1 / 10, 1 / 6
rho = lam / mu
print("rho = %.4f" % rho)
print("P(n>1) = rho^2 = %.4f" % rho**2)
print("P(n>=1) = rho = %.4f, P0 = %.4f" % (rho, 1 - rho))
print("P(n=1) = %.4f" % ((1 - rho) * rho))
