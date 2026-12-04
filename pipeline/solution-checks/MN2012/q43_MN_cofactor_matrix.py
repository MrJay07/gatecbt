# GATE 2012 MN Q43: cofactor matrix of P = [[3,1,2],[2,3,1],[1,2,3]]
P = [[3, 1, 2], [2, 3, 1], [1, 2, 3]]
def minor(M, i, j):
    m = [r[:j] + r[j + 1:] for k, r in enumerate(M) if k != i]
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]
C = [[(-1) ** (i + j) * minor(P, i, j) for j in range(3)] for i in range(3)]
print("cofactor matrix:", C)
det = sum(P[0][j] * C[0][j] for j in range(3))
print("det P =", det)
adj = [[C[j][i] for j in range(3)] for i in range(3)]
print("adjoint (transpose):", adj)
