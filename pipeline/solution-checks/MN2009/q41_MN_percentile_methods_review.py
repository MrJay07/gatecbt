"""MN2009 Q41 review: the 50th percentile by the usual methods, and the count of mines above it."""
import math
data = {"I": 10, "II": 16, "III": 14, "IV": 15, "V": 14, "VI": 12, "VII": 17, "VIII": 13, "IX": 15, "X": 12}
x = sorted(data.values())
n = len(x)
def interp(pos):  # 1-based position with linear interpolation
    lo = math.floor(pos); hi = math.ceil(pos)
    return x[lo - 1] + (pos - lo) * (x[hi - 1] - x[lo - 1])
methods = {
    "median ((n+1)/2 position)": interp((n + 1) * 0.5),
    "inclusive 1+(n-1)p": interp(1 + (n - 1) * 0.5),
    "nearest rank ceil(np)": x[math.ceil(n * 0.5) - 1],
}
print("sorted:", x)
for name, p50 in methods.items():
    above = [m for m, v in data.items() if v > p50]
    print(f"{name:28s} P50 = {p50} -> mines strictly above: {len(above)} {above}")
# percentile rank of each value under three tie rules
for rule in ("below", "mid", "at-or-below"):
    ranks = {}
    for v in sorted(set(x)):
        b = sum(1 for t in x if t < v); e = x.count(v)
        ranks[v] = 100 * {"below": b, "mid": b + e / 2, "at-or-below": b + e}[rule] / n
    cnt = sum(1 for v in x if ranks[v] > 50)
    print(f"percentile rank ({rule:11s}): {ranks} -> mines above 50: {cnt}")
print("5 arises only by splitting the two tied 14s (upper half by position 6-10)")
