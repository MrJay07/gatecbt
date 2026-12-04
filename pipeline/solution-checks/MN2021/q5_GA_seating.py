# GATE 2021 GA Q5: arrangements of P,Q,R,S in a row with R not in 2nd seat from left
from itertools import permutations
import math
allp = list(permutations("PQRS"))
ok = [p for p in allp if p[1] != "R"]
print(f"total = {len(allp)}, with R in seat 2 = {len(allp)-len(ok)}, allowed = {len(ok)}")
print(f"formula 4! - 3! = {math.factorial(4) - math.factorial(3)}")
