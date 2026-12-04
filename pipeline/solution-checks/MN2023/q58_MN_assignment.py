# Q58: optimal assignment by enumeration
from itertools import permutations
C = [[10, 40, 60, 30], [90, 70, 100, 90], [40, 50, 110, 70], [80, 70, 80, 50]]
res = sorted((sum(C[i][p[i]] for i in range(4)), p) for p in permutations(range(4)))
for tot, p in res[:4]:
    print(tot, ["M%d-T%d" % (i + 1, p[i] + 1) for i in range(4)])
print("max (wrong objective):", res[-1][0])
