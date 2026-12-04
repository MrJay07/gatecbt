# GATE 2024 MN Q20: crash the project by one week at least cost
dur = {'A': 5, 'B': 6, 'C': 8, 'D': 3, 'E': 4}
cost = {'A': 4.0, 'B': 2.5, 'C': 2.0, 'D': 3.0, 'E': 4.0}
paths = [['A', 'C', 'E'], ['A', 'B', 'D', 'E']]
def lengths(d):
    return {'-'.join(p): sum(d[a] for a in p) for p in paths}
print("path lengths:", lengths(dur))
T = max(lengths(dur).values())
best = None
for a in dur:
    d2 = dict(dur); d2[a] -= 1
    if max(lengths(d2).values()) == T - 1:
        if best is None or cost[a] < cost[best]:
            best = a
print("cheapest single activity that cuts the project by 1 week:", best, cost[best])
d2 = dict(dur); d2[best] -= 1
print("after crashing:", lengths(d2))
