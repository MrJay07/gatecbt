# GATE 2019 MN Q28: orthogonal matrix -> columns are orthonormal
import math
a = 1 / math.sqrt(2); b = 1 / math.sqrt(6); c = 1 / math.sqrt(3)
A = [[0, 2*b, c], [a, b, -c], [a, -b, c]]
AT = [list(r) for r in zip(*A)]
P = [[sum(AT[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
print("column norms^2: 2a^2 =", 2*a*a, " 6b^2 =", 6*b*b, " 3c^2 =", 3*c*c)
print("A^T A =")
for r in P: print(["%.6f" % x for x in r])
