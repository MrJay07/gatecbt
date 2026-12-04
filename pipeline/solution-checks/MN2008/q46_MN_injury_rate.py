# GATE 2008 MN Q46: injury rate per 1000 persons employed
inj, persons = 16, 800
print("rate = %.2f per 1000 persons" % (inj / persons * 1000))
for opt, r in (("A", 13), ("B", 15), ("D", 25)):
    print("option %s rate %d -> injuries = %.1f" % (opt, r, r * persons / 1000))
