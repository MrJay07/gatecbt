# GATE 2020 MN Q53: assignment problem, brute force over all 4! assignments
import itertools
C = [[6, 10, 5, 4],
     [4, 100, 6, 4],
     [6, 9, 6, 2],
     [3, 7, 6, 4]]
res = sorted((sum(C[g][t] for g, t in enumerate(p)), p) for p in itertools.permutations(range(4)))
for cost, p in res[:5]:
    print(cost, ", ".join(f"G{g+1}-T{t+1}" for g, t in enumerate(p)))
print("minimum cost =", res[0][0])
# Hungarian reduction check
r = [[c - min(row) for c in row] for row in C]
colmin = [min(r[i][j] for i in range(4)) for j in range(4)]
r = [[r[i][j] - colmin[j] for j in range(4)] for i in range(4)]
print("row mins:", [min(row) for row in C], "col mins after row step:", colmin)
for row in r: print(row)
print("lower bound from reductions =", sum(min(row) for row in C) + sum(colmin))
# common mistake: greedy choice of the cheapest remaining cell
used_g, used_t, tot, picks = set(), set(), 0, []
cells = sorted((C[g][t], g, t) for g in range(4) for t in range(4))
for c, g, t in cells:
    if g in used_g or t in used_t: continue
    used_g.add(g); used_t.add(t); tot += c; picks.append(f"G{g+1}-T{t+1}({c})")
print("greedy:", ", ".join(picks), "total =", tot)
print("row-reduction total only =", sum(min(row) for row in C))
