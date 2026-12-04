# GATE 2018 MN Q16: 2x2 transportation table (small box = unit cost, large figure = allocation)
import itertools
cost = [[5, 20], [15, 5]]
alloc = [[10, 5], [0, 15]]
supply, demand = [15, 15], [10, 20]
print("total supply =", sum(supply), " total demand =", sum(demand))
print("row sums =", [sum(r) for r in alloc], " column sums =", [sum(c) for c in zip(*alloc)])
z = sum(cost[i][j] * alloc[i][j] for i in range(2) for j in range(2))
print("cost of given solution =", z)
# MODI: basic cells (1,1),(1,2),(2,2)
u1 = 0; v1 = cost[0][0] - u1; v2 = cost[0][1] - u1; u2 = cost[1][1] - v2
print(f"u1={u1}, u2={u2}, v1={v1}, v2={v2}; reduced cost of (S2,D1) = {cost[1][0] - u2 - v1}")
# brute force over x21 = t
best = min((5 * (10 - t) + 20 * (5 + t) + 15 * t + 5 * (15 - t), t) for t in range(0, 11))
print("min cost over all feasible plans (cost, x21) =", best)
