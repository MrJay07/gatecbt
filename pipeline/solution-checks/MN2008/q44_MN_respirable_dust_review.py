# GATE 2008 MN Q44 (review): respirable dust concentration from a cumulative size distribution.
C_total = 20.0  # mg/m3
cum = [(1, 1), (5, 5), (10, 10), (20, 20), (50, 50)]  # size up to (um), cumulative wt %

for d, p in cum:
    print("finer than %2d um: %3d%% -> %.2f mg/m3" % (d, p, C_total * p / 100))

print("respirable taken as finer than 10 um (key, option B): %.2f mg/m3" % (C_total * 0.10))
print("respirable taken as finer than 5 um (option D):       %.2f mg/m3" % (C_total * 0.05))

# For comparison only: BMRC curve (penetration 1 - (d/7.07)^2 below 7.07 um), mass spread uniformly in each band
def bmrc(d):
    return max(0.0, 1 - (d / 7.07) ** 2)

edges = [(0, 1, 1), (1, 5, 4), (5, 10, 5)]  # (from, to, wt % in band)
frac = 0.0
n = 2000
for a, b, w in edges:
    s = sum(bmrc(a + (b - a) * (i + 0.5) / n) for i in range(n)) / n
    frac += w * s
print("BMRC-weighted respirable fraction ~ %.2f %% -> %.2f mg/m3" % (frac, C_total * frac / 100))
