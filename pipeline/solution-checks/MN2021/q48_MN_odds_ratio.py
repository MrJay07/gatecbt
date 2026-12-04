# GATE 2021 MN Q48 - odds ratio roof-bolter vs loader operators
a, b, c, d = 13, 12, 35, 72
OR = (a / b) / (c / d)
RR = (a / (a + b)) / (c / (c + d))
print("odds bolter = %.4f, odds loader = %.4f" % (a / b, c / d))
print("odds ratio = %.4f -> %.2f" % (OR, OR))
print("mistakes: risk ratio %.2f ; inverted OR %.2f" % (RR, 1 / OR))
