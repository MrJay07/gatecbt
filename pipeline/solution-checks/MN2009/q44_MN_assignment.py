# GATE 2009 MN Q44: 4x4 assignment problem, brute force over all permutations
from itertools import permutations
C = [[61, 92, 52, 72],
     [42, 49, 69, 85],
     [47, 59, 80, 71],
     [65, 70, 68, 72]]
res = sorted((sum(C[i][p[i]] for i in range(4)), p) for p in permutations(range(4)))
for cost, p in res[:4]:
    print(cost, ["T%d-M%d" % (i + 1, p[i] + 1) for i in range(4)])
print("worst =", res[-1][0])
costs = sorted(set(c for c, _ in res))
for opt in (210, 215, 220, 286):
    print("option", opt, "attainable:", opt in costs)
print("row-minimum lower bound =", sum(min(r) for r in C))
# Hungarian steps shown in the solution
A = [[c - min(r) for c in r] for r in C]
print("row-reduced:", A)
cm = [min(A[i][j] for i in range(4)) for j in range(4)]
A = [[A[i][j] - cm[j] for j in range(4)] for i in range(4)]
print("column minima:", cm, "-> reduced:", A)
rows_cov, cols_cov = {3}, {0, 2}          # lines: row T4, columns M1 and M3
unc = [A[i][j] for i in range(4) for j in range(4) if i not in rows_cov and j not in cols_cov]
k = min(unc)
B = [[A[i][j] - k if (i not in rows_cov and j not in cols_cov) else
      A[i][j] + k if (i in rows_cov and j in cols_cov) else A[i][j] for j in range(4)] for i in range(4)]
print("min uncovered =", k, "-> adjusted:", B)
