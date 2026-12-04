# GATE 2018 MN Q34: inverse-distance weighting, A 30% @90 m, B 36% @60 m, C 42% @60 m
d = {'A': (30, 90), 'B': (36, 60), 'C': (42, 60)}
for p in (1, 2):
    num = sum(g / r**p for g, r in d.values())
    den = sum(1 / r**p for g, r in d.values())
    print("power", p, ": num =", round(num, 6), " den =", round(den, 8), " grade =", round(num/den, 4))
print("simple mean =", sum(g for g, r in d.values())/3)
