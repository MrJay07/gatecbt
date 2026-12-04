# GATE 2016 MN Q54 - equitable match factor allocation of 15 dumpers to two shovels
L1, C1, L2, C2, N = 5.0, 30.0, 4.0, 32.0, 15
n1 = N * (C1 / L1) / (C1 / L1 + C2 / L2)
print("equal-MF split: n1 = %.4f, n2 = %.4f" % (n1, N - n1))
for a, b in [(6, 9), (7, 8), (9, 6), (8, 7)]:
    m1, m2 = a * L1 / C1, b * L2 / C2
    print("(%d,%d): MF1 = %.4f, MF2 = %.4f, |diff| = %.4f" % (a, b, m1, m2, abs(m1 - m2)))
