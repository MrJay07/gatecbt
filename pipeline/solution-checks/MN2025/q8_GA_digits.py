# GATE 2025 GA Q8: PQRST uses 1..5 once each; P<Q, S>P>T, R<T
from itertools import permutations
sols = [(p, q, r, s, t) for p, q, r, s, t in permutations(range(1, 6))
        if p < q and s > p > t and r < t]
for x in sols:
    print("PQRST =", "".join(map(str, x)))
print("possible P values:", sorted({x[0] for x in sols}))
