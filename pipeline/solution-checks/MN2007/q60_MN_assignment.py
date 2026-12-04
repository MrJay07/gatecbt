# GATE 2007 MN Q60: assignment problem, enumerate all 3! assignments
from itertools import permutations
cost = {"A": [19, 28, 31], "B": [11, 17, 16], "C": [12, 15, 13]}
mach = "XYZ"
res = []
for perm in permutations(range(3)):
    tot = sum(cost[j][m] for j, m in zip("ABC", perm))
    res.append((tot, "".join("%s-%s " % (j, mach[m]) for j, m in zip("ABC", perm))))
for tot, s in sorted(res):
    print(s, tot)
# Hungarian check: row reduction then column reduction
rows = [[c - min(r) for c in r] for r in cost.values()]
cols = list(zip(*rows))
red = [[rows[i][j] - min(cols[j]) for j in range(3)] for i in range(3)]
print("row minima:", [min(r) for r in cost.values()])
print("after row reduction:", rows)
print("column minima:", [min(c) for c in cols])
print("reduced matrix:", red)
