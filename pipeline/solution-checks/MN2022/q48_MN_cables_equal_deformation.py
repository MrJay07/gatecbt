# GATE 2022 MN Q48 - two cables, equal deformation, location of load on 1 m bar
E1, E2, Lbar = 50.0, 200.0, 1.0
# equal L and A: delta = F L/(A E) equal -> F2/F1 = E2/E1
r = E2 / E1
F1, F2 = 1 / (1 + r), r / (1 + r)   # fractions of F
x = F2 * Lbar  # moments about load point: F1*x = F2*(L-x)  ->  x = F2*L/(F1+F2)
print("F2/F1 = %.1f, F1 = %.2fF, F2 = %.2fF" % (r, F1, F2))
print("x from cable-1 = %.4f m -> %.1f" % (x, x))
print("check moments: F1*x = %.3f, F2*(L-x) = %.3f" % (F1 * x, F2 * (Lbar - x)))
