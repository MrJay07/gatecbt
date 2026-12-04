# GATE 2023 GA Q3: shadings of a 3x3 grid with exactly one shaded cell in each row and column
from itertools import product
from math import factorial

n = 3
count = 0
for cells in product(range(n), repeat=n):          # column chosen in each row
    if len(set(cells)) == n:                         # no column used twice
        count += 1
print(f"brute-force count = {count}")
print(f"3! = {factorial(3)}")
print(f"wrong: 3^3 (rows only) = {n**n}, n^2 cells = {n*n}")
