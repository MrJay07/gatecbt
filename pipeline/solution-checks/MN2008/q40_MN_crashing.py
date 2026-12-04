# GATE 2008 MN Q40: crashing a serial project after 45 days
dur = {"A": 40, "B": 15, "C": 35}
cc = {"A": 15, "B": 25, "C": 20}   # million Rs per day crashed
base_cost, t_now, crash = 1200, 45, 5
start = {"A": 0, "B": 40, "C": 55}
for k in dur:
    end = start[k] + dur[k]
    state = "finished" if end <= t_now else ("in progress, %d d left" % (end - t_now) if start[k] < t_now else "not started")
    print(k, "start", start[k], "end", end, "->", state)
print("project length =", sum(dur.values()))
avail = [k for k in dur if start[k] + dur[k] > t_now]
best = min(avail, key=lambda k: cc[k])
print("crashable:", avail, " cheapest:", best)
print("cost = %d + %d x %d = %d" % (base_cost, crash, cc[best], base_cost + crash * cc[best]))
print("if A could be crashed: %d" % (base_cost + crash * cc["A"]))
