# GATE 2011 MN Q5: rectangle of fixed perimeter P with the largest area
P = 40.0
best = max(((L, (P/2 - L)) for L in [i/1000 for i in range(1, 20000)]), key=lambda t: t[0]*t[1])
L, B = best
print(f"P={P}: best L={L:.3f}, B={B:.3f}, L/B={L/B:.3f}, area={L*B:.3f}")
for ratio in (2.5, 1.5, 2.0, 1.0):
    B = P/(2*(1+ratio)); L = ratio*B
    print(f"L = {ratio} B: area = {L*B:.3f}")
