# GATE 2012 GA Q62: percentage increase in runs 2009 -> 2010
d = {"P": (802, 1008), "Q": (765, 912), "R": (429, 619), "S": (501, 701)}
for k, (a, b) in d.items():
    print(k, "increase =", b - a, "; % =", round((b - a) / a * 100, 2))
