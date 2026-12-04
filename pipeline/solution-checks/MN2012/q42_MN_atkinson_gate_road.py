# GATE 2012 MN Q42: Atkinson pressure loss in a 1000 m x 4.5 m x 2 m gate road at 17 m3/s
k, L, b, h, Q = 0.01, 1000.0, 4.5, 2.0, 17.0
C = 2 * (b + h); A = b * h
p = k * C * L * Q ** 2 / A ** 3
print("C =", C, "m; A =", A, "m2; R = kCL/A^3 =", round(k * C * L / A ** 3, 5))
print("p = kCLQ^2/A^3 =", round(p, 3), "Pa")
print("A^2 instead of A^3:", round(k * C * L * Q ** 2 / A ** 2, 3))
print("air power p*Q:", round(p * Q, 3), "W; kCLQ^3/A^2:", round(k * C * L * Q ** 3 / A ** 2, 2))
