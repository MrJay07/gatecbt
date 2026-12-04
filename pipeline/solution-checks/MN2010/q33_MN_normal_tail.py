# GATE 2010 MN Q33: pull ~ N(mean 100 t, variance 100 t^2); P(X > 110)
from math import erf, sqrt
mu, var, x = 100.0, 100.0, 110.0
sd = sqrt(var)
z = (x - mu) / sd
phi = 0.5 * (1 + erf(z / sqrt(2)))
print("sd =", sd, " z =", z)
print("P(X<=110) = Phi(1) =", round(phi, 4))
print("P(X>110) = 1 - Phi(1) =", round(1 - phi, 4), "-> 0.16")
print("two-tailed P(|Z|>1) =", round(2 * (1 - phi), 4), "(distractor 0.32)")
print("wrong sd = variance = 100: z =", (x - mu) / var, " P =", round(1 - 0.5 * (1 + erf(0.1 / sqrt(2))), 4))
