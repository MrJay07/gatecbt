# GATE 2021 GA Q3: two fair dice, probability both show an even number
from fractions import Fraction
from itertools import product
outcomes = list(product(range(1, 7), repeat=2))
fav = [o for o in outcomes if o[0] % 2 == 0 and o[1] % 2 == 0]
p = Fraction(len(fav), len(outcomes))
print(f"favourable = {len(fav)}, total = {len(outcomes)}, P = {p} = {float(p)}")
print(f"product rule (3/6)*(3/6) = {Fraction(3,6)*Fraction(3,6)}")
