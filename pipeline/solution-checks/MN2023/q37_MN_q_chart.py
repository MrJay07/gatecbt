# Q37: Q-system chart reading (Grimstad & Barton 1993)
import math
D, ESR, Q = 8.0, 1.0, 1.0
De = D / ESR
print("equivalent dimension De =", De)
# chart's right-hand bolt-length scale: span 5 -> 2.4 m, span 10 -> 3.0 m
f = math.log10(De / 5) / math.log10(10 / 5)
Lb_log = 2.4 + f * (3.0 - 2.4)
Lb_lin = 2.4 + (De - 5) / (10 - 5) * (3.0 - 2.4)
print("bolt length, log interpolation =", round(Lb_log, 3), "m; linear =", round(Lb_lin, 3), "m")
print("empirical formula 2 + 0.15 B/ESR =", 2 + 0.15 * D / ESR, "m")
print("wall Q (5Q for 0.1<Q<10) =", 5 * Q)
