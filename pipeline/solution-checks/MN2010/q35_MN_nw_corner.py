# GATE 2010 MN Q35: North-West corner rule
cost = [[7, 3, 6], [5, 4, 9], [8, 6, 7]]
supply = [60, 60, 80]
demand = [50, 120, 30]
s, d = supply[:], demand[:]
i = j = 0; total = 0
while i < 3 and j < 3:
    q = min(s[i], d[j])
    total += q * cost[i][j]
    print(f"S{i+1}->D{j+1}: {q} x {cost[i][j]} = {q*cost[i][j]}")
    s[i] -= q; d[j] -= q
    if s[i] == 0 and i < 2:
        i += 1
    elif d[j] == 0:
        j += 1
    else:
        i += 1
print("NW corner total cost =", total)

# compare: least-cost method
s, d = supply[:], demand[:]; tot = 0
cells = sorted(((cost[i][j], i, j) for i in range(3) for j in range(3)))
for c, i, j in cells:
    q = min(s[i], d[j])
    if q > 0:
        tot += q * c; s[i] -= q; d[j] -= q
print("least-cost method total =", tot)
