# GATE 2020 GA Q7: brute-force the circular seating (8 seats, seat index increases to each person's right)
from itertools import permutations
people = "PQRSTUVW"
sols = []
for perm in permutations(people):
    seat = {p: i for i, p in enumerate(perm)}
    if seat["R"] != 0:          # fix R at seat 0 to remove rotations
        continue
    right = lambda p, k: perm[(seat[p] + k) % 8]
    left = lambda p, k: perm[(seat[p] - k) % 8]
    opp = lambda p: perm[(seat[p] + 4) % 8]
    if opp("S") != "W": continue
    if right("R", 2) != "U": continue
    if left("R", 3) != "T": continue
    if "V" not in (right("S", 1), left("S", 1)): continue
    sols.append(perm)
print("number of valid arrangements:", len(sols))
for s in sols:
    print("seats 0..7 (to the right of R):", " ".join(s))
def check(name, f):
    vals = [f(s) for s in sols]
    print(f"{name}: true in {sum(vals)} of {len(vals)} -> must be true: {all(vals)}")
nb = lambda s, a, b: abs(s.index(a) - s.index(b)) in (1, 7)
check("(A) P neighbour of R", lambda s: nb(s, "P", "R"))
check("(B) Q neighbour of R", lambda s: nb(s, "Q", "R"))
check("(C) P not opposite Q", lambda s: (s.index("P") - s.index("Q")) % 8 != 4)
check("(D) R is left neighbour of S", lambda s: s[(s.index("S") - 1) % 8] == "R")
