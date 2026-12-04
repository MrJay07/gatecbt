# GATE 2008 MN Q24: location of a washery serving mines along a straight road
x = {"A": 0.0, "B": 1.0, "C": 3.0, "D": 7.0}   # km from A (1 km, 2 km, 4 km spacings)
w = {"A": 1.0, "B": 2.0, "C": 1.0, "D": 3.0}   # Mt/y
W = sum(w.values())
xcg = sum(w[k] * x[k] for k in x) / W
print(f"sum w*x = {sum(w[k]*x[k] for k in x):.0f} Mt.km, sum w = {W:.0f} Mt")
print(f"centre of gravity = {xcg:.4f} km -> {xcg:.2f} km")
def tkm(p):
    return sum(w[k] * abs(p - x[k]) for k in x)
for p in [3.0, xcg, 3.81, 3.91, 4.01]:
    print(f"total Mt.km if washery at {p:.3f} km = {tkm(p):.3f}")
print("weighted median: cumulative weights from A:", [sum(list(w.values())[:i+1]) for i in range(4)], "half =", W/2)
