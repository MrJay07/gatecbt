# GATE 2017 MN Q35: least-cost (matrix minimum) method, mines A,B,C -> plants P,Q,R
cost = {('A','P'):15, ('A','Q'):20, ('A','R'):60,
        ('B','P'):5,  ('B','Q'):40, ('B','R'):20,
        ('C','P'):30, ('C','Q'):10, ('C','R'):50}
supply = {'A':700, 'B':1200, 'C':1100}
demand = {'P':1000, 'Q':1000, 'R':1000}
print("supply", sum(supply.values()), "demand", sum(demand.values()))
s, d = dict(supply), dict(demand)
total, alloc = 0, []
while sum(s.values()) > 0:
    cells = [(c, i, j) for (i, j), c in cost.items() if s[i] > 0 and d[j] > 0]
    c, i, j = min(cells)
    q = min(s[i], d[j])
    s[i] -= q; d[j] -= q
    alloc.append((i, j, q, c, q*c)); total += q*c
for a in alloc: print("%s->%s  %5d t x %2d = %6d" % a)
print("number of allocations =", len(alloc), "(m+n-1 = 5)")
print("total cost (Rs) =", total)
# NW corner for comparison (common mistake)
s, d = dict(supply), dict(demand); i_list, j_list = list(s), list(d); i = j = 0; nw = 0
while i < 3 and j < 3:
    q = min(s[i_list[i]], d[j_list[j]]); nw += q*cost[(i_list[i], j_list[j])]
    s[i_list[i]] -= q; d[j_list[j]] -= q
    if s[i_list[i]] == 0: i += 1
    else: j += 1
print("NW-corner cost (Rs) =", nw)
