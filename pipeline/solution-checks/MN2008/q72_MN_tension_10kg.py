# GATE 2008 MN Q72: tension in the cord holding the 10 kg block
g = 1.0
a = (10 - 5 - 0.2 * 5) / 20 * g        # from Q71: g/5
T2 = 10 * (g - a)
print(f"a = {a} g; T(10 kg cord) = 10(g - a) = {T2} g")
print(f"(static weight 10g; using a = g/4 without friction: {10*(1-0.25)} g)")
