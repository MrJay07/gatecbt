# GATE 2025 MN Q14: a 3x3 matrix of rank 2 has determinant 0 (example)
def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
A = [[1, 2, 3], [0, 1, 4], [1, 3, 7]]   # row3 = row1 + row2 -> rank 2
print("example det =", det3(A))
