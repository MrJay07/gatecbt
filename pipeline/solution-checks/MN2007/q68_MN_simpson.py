# GATE 2007 MN Q68: Simpson's 1/3 rule with h = 0.1
h = 0.1
f0, f1, f2 = 9.0, 12.0, 15.0
I = h / 3 * (f0 + 4 * f1 + f2)
print("f0 + 4 f1 + f2 =", f0 + 4 * f1 + f2)
print("I = %.4f" % I)
print("trapezoidal: %.4f" % (h / 2 * (f0 + 2 * f1 + f2)))
