# GATE 2013 MN Q24: optimum 2-D pit for a block-value section, slope 1:1
# Square blocks, 1:1 slope -> depths of adjacent columns differ by at most one block.
from itertools import product
B = [[-1, -1, 1, -1, 0, -1],
     [-1, 0, 0, 0, -1, -2],
     [-5, -3, -2, 5, -2, -3]]
nr, nc = len(B), len(B[0])
best, best_prof = None, []
for prof in product(range(nr+1), repeat=nc):
    if any(abs(prof[j]-prof[j+1]) > 1 for j in range(nc-1)):
        continue
    v = sum(B[r][c] for c in range(nc) for r in range(prof[c]))
    if best is None or v > best:
        best, best_prof = v, [prof]
    elif v == best:
        best_prof.append(prof)
print("optimum pit value =", best)
print("optimal depth profiles (blocks mined per column):", best_prof)
# the cone under the +5 block (row 3, col 4)
cone = [(0, c) for c in range(1, 6)] + [(1, c) for c in range(2, 5)] + [(2, 3)]
print("cone of +5 block:", [B[r][c] for r, c in cone], "sum =", sum(B[r][c] for r, c in cone))
print("positive blocks only (no slope):", sum(x for row in B for x in row if x > 0))
