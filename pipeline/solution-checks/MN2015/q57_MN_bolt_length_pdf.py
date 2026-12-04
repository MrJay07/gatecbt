# GATE 2015 MN Q57: P(-c <= X <= c) = 0.95 for f(x) = (1 - 3x)/4 on [-2, 2]
f = lambda x: (1 - 3 * x) / 4
F = lambda a, b: ((b - 1.5 * b * b) - (a - 1.5 * a * a)) / 4
print("total probability over [-2, 2] =", F(-2, 2))
print("f(2) =", f(2), " (negative: the printed density is not valid for x > 1/3)")
# P(-c<=X<=c) = c/2
c = 0.95 * 2
print("c =", c, " check P =", F(-c, c))
print("mistake - setting c = 0.95 directly:", 0.95)
print("mistake - using P = c/4 gives c =", 0.95 * 4, "(impossible, beyond x = 2)")
