# GATE 2008 MN Q70: composite alumina grade in a borehole, cut-off 40 %
iv = [(3, 44), (2, 42), (3, 41), (2, 39)]  # (thickness m, grade %), top to bottom
full = sum(t * g for t, g in iv) / sum(t for t, _ in iv)
ore = [(t, g) for t, g in iv if g >= 40]
excl = sum(t * g for t, g in ore) / sum(t for t, _ in ore)
print(f"composite over all 10 m = {full:.3f} %  (>= 40 % cut-off: {full >= 40})")
print(f"composite of the three >= 40 % intervals (8 m) = {excl:.3f} %")
print(f"(339 grade-metres spread over 10 m = {sum(t*g for t,g in ore)/10:.2f} %)")
# running composite from the top
cum_t = cum_tg = 0
for t, g in iv:
    cum_t += t; cum_tg += t * g
    print(f"  to {cum_t} m: running composite {cum_tg / cum_t:.3f} %")
