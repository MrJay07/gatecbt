# GATE 2012 MN Q41: area from irregularly spaced offsets, trapezoidal rule
x = [0.00, 0.60, 1.40, 2.40, 2.70, 3.75, 4.35]
y = [7.2, 11.9, 14.4, 6.0, 6.1, 11.8, 12.4]
A = 0
for i in range(len(x) - 1):
    s = (x[i + 1] - x[i]) * (y[i] + y[i + 1]) / 2
    print("strip %d: %.2f x (%.1f+%.1f)/2 = %.4f" % (i + 1, x[i + 1] - x[i], y[i], y[i + 1], s))
    A += s
print("area =", round(A, 4), "m^2")
print("mistake: mean offset x base:", round(sum(y) / len(y) * 4.35, 3))
