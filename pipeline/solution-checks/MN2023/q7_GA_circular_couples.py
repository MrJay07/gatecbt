# GATE 2023 GA Q7: 3 couples at a round table (rotations identical), each husband next to his wife
from itertools import permutations
from math import factorial

people = ['H1', 'W1', 'H2', 'W2', 'H3', 'W3']
seen = set()
good = 0
for p in permutations(people):
    # canonical form under rotation: rotate so that H1 is in seat 0
    k = p.index('H1')
    canon = p[k:] + p[:k]
    if canon in seen:
        continue
    seen.add(canon)
    ok = all(abs(canon.index(f'H{i}') - canon.index(f'W{i}')) in (1, 5) for i in (1, 2, 3))
    good += ok
print(f"distinct circular arrangements = {len(seen)} (= 5! = {factorial(5)})")
print(f"arrangements with every couple adjacent = {good}")
print(f"formula (3-1)! * 2^3 = {factorial(2) * 2**3}")
print(f"wrong: no restriction (6-1)! = {factorial(5)}, linear 6! = {factorial(6)}, linear 3!*2^3 = {factorial(3) * 8}")
