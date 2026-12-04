# GATE 2022 MN Q62 - integral of x ln(1+x) from 0 to 1
import math
def F(x):  # antiderivative: (x^2-1)/2 ln(1+x) - x^2/4 + x/2
    return (x * x - 1) / 2 * math.log(1 + x) - x * x / 4 + x / 2
exact = F(1) - F(0)
# Simpson check
n = 1000; h = 1 / n
s = sum((1 if k in (0, n) else (4 if k % 2 else 2)) * (k * h) * math.log(1 + k * h) for k in range(n + 1)) * h / 3
print("analytic = %.6f, Simpson = %.6f -> %.2f" % (exact, s, exact))
print("if log10: %.4f -> %.2f" % (exact / math.log(10), exact / math.log(10)))
