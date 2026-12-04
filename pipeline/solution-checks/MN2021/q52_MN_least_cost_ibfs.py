# GATE 2021 MN Q52 - transportation problem, least-cost initial BFS
cost = [[20, 30, 110, 70], [10, 0, 60, 10], [50, 80, 150, 90]]
supply = [600, 100, 1000]
demand = [700, 500, 300, 200]
def least_cost(cost, s, d):
    s, d = s[:], d[:]
    cells = sorted((cost[i][j], i, j) for i in range(len(s)) for j in range(len(d)))
    alloc, total = [], 0
    for c, i, j in cells:
        q = min(s[i], d[j])
        if q > 0:
            s[i] -= q; d[j] -= q
            alloc.append((i + 1, j + 1, q, c)); total += q * c
    return alloc, total
alloc, total = least_cost(cost, supply, demand)
for i, j, q, c in alloc:
    print("F%d-D%d: %d t x %d = %d" % (i, j, q, c, q * c))
print("least-cost IBFS total = %d" % total)
def nw(cost, s, d):
    s, d = s[:], d[:]; i = j = 0; total = 0
    while i < len(s) and j < len(d):
        q = min(s[i], d[j]); total += q * cost[i][j]; s[i] -= q; d[j] -= q
        if s[i] == 0: i += 1
        else: j += 1
    return total
print("mistake (north-west corner) = %d" % nw(cost, supply, demand))
