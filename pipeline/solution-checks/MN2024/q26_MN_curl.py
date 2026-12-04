# GATE 2024 MN Q26: curl of F = (2x, 3y, 4z), numerical partial derivatives
def F(x, y, z):
    return (2*x, 3*y, 4*z)
h = 1e-6
p = (0.7, -1.3, 2.1)
def d(i, j):  # dF_i/dx_j
    a = list(p); b = list(p); a[j] += h; b[j] -= h
    return (F(*a)[i] - F(*b)[i]) / (2*h)
curl = (d(2, 1) - d(1, 2), d(0, 2) - d(2, 0), d(1, 0) - d(0, 1))
print("curl =", curl, " |curl| =", sum(c*c for c in curl) ** 0.5)
print("div =", d(0, 0) + d(1, 1) + d(2, 2))
