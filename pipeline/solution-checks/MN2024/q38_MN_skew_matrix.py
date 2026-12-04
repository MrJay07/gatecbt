# GATE 2024 MN Q38: B = A - A^T
A = [[1, 4, 3], [5, 2, 1], [6, 4, 3]]
AT = [[A[j][i] for j in range(3)] for i in range(3)]
B = [[A[i][j] - AT[i][j] for j in range(3)] for i in range(3)]
BT = [[B[j][i] for j in range(3)] for i in range(3)]
print("B =", B)
print("B^T == -B :", all(BT[i][j] == -B[i][j] for i in range(3) for j in range(3)))
print("B^T == B  :", BT == B)
