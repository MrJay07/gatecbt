# GATE 2007 MN Q58: expected value of a discrete random variable
xs = [4, 8, 12, 16]
p = [0.25] * 4
ex = sum(x * q for x, q in zip(xs, p))
print("sum p =", sum(p))
print("E[X] =", ex)
