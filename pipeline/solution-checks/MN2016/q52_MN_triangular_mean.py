# GATE 2016 MN Q52 - mean of triangular pdf (0, 0.5, 2.0)
import math
a, c, b = 0.0, 0.5, 2.0
h = 2 / (b - a)
mean = (a + b + c) / 3
# numerical check
N = 200000
s = 0.0; area = 0.0
for i in range(N):
    x = (i + 0.5) * (b - a) / N
    f = h * x / c if x <= c else h * (b - x) / (b - c)
    s += x * f * (b - a) / N; area += f * (b - a) / N
print("peak f = %.4f, area = %.6f, mean (formula) = %.6f, mean (numeric) = %.6f" % (h, area, mean, s))
print("median = %.4f" % (b - math.sqrt((b - a) * (b - c) / 2)))
