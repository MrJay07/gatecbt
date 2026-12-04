# GATE 2012 MN Q23: reliability of four elements in parallel
from math import prod
R = [0.80, 0.82, 0.85, 0.90]
Rp = 1 - prod(1 - r for r in R)
Rs = prod(R)
print(f"product of unreliabilities = {prod(1-r for r in R):.5f}")
print(f"parallel reliability = {Rp:.5f}")
print(f"series reliability (wrong model) = {Rs:.4f}")
print(f"mean reliability = {sum(R)/4:.4f}")
