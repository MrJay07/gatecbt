# GATE 2008 MN Q61: ultimate pit in a 2D block model with 1:1 slopes (brute force)
from itertools import product
V = {  # (row, col): value
    (1, 1): -1, (1, 2): -1, (1, 3): 1, (1, 4): -1,
    (2, 1): -1, (2, 2): 1, (2, 3): 3, (2, 4): -1,
    (3, 1): -1, (3, 2): -1, (3, 3): -1, (3, 4): -1,
}
blocks = sorted(V)
def feasible(S):
    for (r, c) in S:
        if r > 1:
            for dc in (-1, 0, 1):
                cc = c + dc
                if 1 <= cc <= 4 and (r - 1, cc) not in S:
                    return False
    return True
best = []
for bits in product((0, 1), repeat=len(blocks)):
    S = {b for b, k in zip(blocks, bits) if k}
    if feasible(S):
        best.append((sum(V[b] for b in S), len(S), sorted(S)))
best.sort(key=lambda t: (-t[0], t[1]))
print("top feasible pits (value, size, blocks):")
for t in best[:4]:
    print(" ", t)
opts = {
    "A": {(1, 1), (1, 2), (1, 3), (2, 2)},
    "B": {(1, 2), (1, 3), (1, 4), (2, 3)},
    "C": {(1, 3), (2, 4)},
    "D": {(1, 3), (1, 4), (2, 4)},
}
for k, S in opts.items():
    print(k, "value =", sum(V[b] for b in S), "feasible =", feasible(S))
