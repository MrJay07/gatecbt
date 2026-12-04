# GATE 2014 MN Q12: a = 2i - 3j, b = k i + 4j orthogonal -> a.b = 0
a = (2, -3)
# a.b = 2k - 12 = 0
k = 12 / 2
print("k =", k, " check a.b =", a[0] * k + a[1] * 4)
print("mistake (sign of j ignored, 2k + 12 = 0): k =", -12 / 2)
print("mistake (parallel instead, k/2 = 4/-3): k =", round(2 * 4 / -3, 4))
