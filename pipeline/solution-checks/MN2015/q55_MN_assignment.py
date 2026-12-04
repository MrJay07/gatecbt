# GATE 2015 MN Q55: assignment problem by brute force
import itertools
C = [[27, 35, 36, 30],
     [33, 37, 36, 35],
     [30, 26, 28, 24],
     [38, 29, 35, 33]]
res = sorted((sum(C[j][p[j]] for j in range(4)), p) for p in itertools.permutations(range(4)))
for cost, p in res[:5]:
    print(cost, ["J%d-M%d" % (j + 1, p[j] + 1) for j in range(4)])
print("minimum cost =", res[0][0])
print("row-minimum sum (lower bound, infeasible):", sum(min(r) for r in C))
rr = [[v - min(r) for v in r] for r in C]
cm = [min(rr[j][k] for j in range(4)) for k in range(4)]
red = [[rr[j][k] - cm[k] for k in range(4)] for j in range(4)]
print("row-reduced:", rr)
print("column minima:", cm)
print("fully reduced:", red)
