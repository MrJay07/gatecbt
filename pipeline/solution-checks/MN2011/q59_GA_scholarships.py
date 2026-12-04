# GATE 2011 GA Q59 - 3 scholarships to 4 applicants, repetition allowed
from itertools import product
print("4^3 =", 4**3, "; brute force =", len(list(product(range(4), repeat=3))), "; 3^4 =", 3**4, "; 4P3/4C3 =", 24, 4)
