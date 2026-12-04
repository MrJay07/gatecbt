# GATE 2023 GA Q4: smallest N that guarantees two balls of the same colour (4 R, 5 G, 6 B)
from itertools import combinations

balls = ['R'] * 4 + ['G'] * 5 + ['B'] * 6
for N in range(1, len(balls) + 1):
    # worst case: does some draw of N balls have all colours distinct?
    all_distinct_possible = any(len(set(c)) == N for c in combinations(balls, N))
    if not all_distinct_possible:
        print(f"N = {N}: every draw has a repeated colour")
        break
    print(f"N = {N}: a draw with all colours different exists")
print("pigeonhole: colours + 1 =", 3 + 1)
