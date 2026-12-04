# GATE 2014 MN Q45 - equivalent length of a bend (shock loss) and of the airway
X, rho, k = 0.07, 1.2, 0.01
a = 2.2
A, per = a * a, 4 * a
Le = X * rho * A / (2 * k * per)
print("A =", A, " per =", per)
print("equivalent length of bend Le = X rho A/(2 k per) =", round(Le, 4))
print("airway equivalent length L + Le =", round(500 + Le, 4))
print("mistake, rho left out:", round(X * A / (2 * k * per), 4), round(500 + X * A / (2 * k * per), 4))
