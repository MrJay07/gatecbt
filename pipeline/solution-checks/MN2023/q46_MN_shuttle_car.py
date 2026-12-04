# Q46: continuous miner with one shuttle car
P2 = 240.0
cap, cycle = 10.0, 4.0
P1 = cap * 60 / cycle
red = (P2 - P1) / P2 * 100
print("one-car output =", P1, "t/h; reduction =", round(red, 2), "% ->", f"{red:.1f}")
print("wrong base (relative to one car):", round((P2 - P1) / P1 * 100, 1))
