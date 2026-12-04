# GATE 2014 MN Q54 - inherent availability from failure and repair rates
lam, mu = 0.06, 0.04
MTBF, MTTR = 1 / lam, 1 / mu
A = MTBF / (MTBF + MTTR)
print("MTBF =", round(MTBF, 4), " MTTR =", MTTR, " A % =", round(100 * A, 4), " = mu/(lam+mu):", round(100 * mu / (lam + mu), 4))
print("mistake lam/(lam+mu) % =", round(100 * lam / (lam + mu), 4))
