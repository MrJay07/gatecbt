# GATE 2024 MN Q58: Lane mine-limited cut-off grade and copper produced
h = 3200.0          # INR per t ore milled
r = 10000.0         # INR per t Cu
s = 650000.0        # INR per t Cu
y = 1.0
gm = h / ((s - r) * y)
print(f"mine-limited cut-off = {gm:.5f} = {gm*100:.3f} % Cu")
bins = [(0.3, 0.4, 5), (0.4, 0.5, 5), (0.5, 0.6, 5), (0.6, 0.7, 5), (0.7, 0.8, 5)]
ore = cu = 0.0
for lo, hi, t in bins:
    g = (lo + hi) / 2
    if g > gm * 100:
        ore += t; cu += t * g / 100 * y
        print(f"  {lo}-{hi}%: {t} Mt at {g}% -> {t*g/100:.4f} Mt Cu (ore)")
    else:
        print(f"  {lo}-{hi}%: waste (mean {g}% <= cut-off)")
print(f"ore = {ore} Mt, mean grade = {cu/ore*100:.3f} %, copper = {cu:.4f} Mt -> {cu:.2f}")
allcu = sum(t * (lo + hi) / 200 for lo, hi, t in bins)
print(f"mistake: all material milled -> {allcu:.4f} Mt; including 0.4-0.5 bin -> {cu + 5*0.0045:.4f} Mt")
