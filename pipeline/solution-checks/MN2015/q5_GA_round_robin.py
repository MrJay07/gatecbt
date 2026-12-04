# GATE 2015 MN GA Q5: single round robin among 5 teams = C(5,2) matches
from itertools import combinations
from math import comb
teams = "ABCDE"
pairs = list(combinations(teams, 2))
print("C(5,2) =", comb(5, 2), "; enumerated pairs =", len(pairs))
print("ordered pairs (home and away) would be", 5 * 4)
print("matches for one team =", 5 - 1)
