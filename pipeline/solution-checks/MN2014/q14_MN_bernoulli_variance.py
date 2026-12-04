# GATE 2014 MN Q14: X = 1 for head, 0 for tail, fair coin
p = 0.5
E = 0 * (1 - p) + 1 * p
E2 = 0 ** 2 * (1 - p) + 1 ** 2 * p
var = E2 - E ** 2
print("E[X] =", E, " E[X^2] =", E2, " Var =", var, " p(1-p) =", p * (1 - p))
print("standard deviation =", var ** 0.5)
