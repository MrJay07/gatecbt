# GATE 2009 MN Q49: break-even depth, shaft 2.64D + 34.8 vs incline 0.96L, L = 3D
D = 34.8 / (0.96 * 3 - 2.64)
print("break-even depth D = %.2f m" % D)
for d in (100, 145, 200):
    print("D=%d m: shaft %.2f, incline %.2f lakh" % (d, 2.64 * d + 34.8, 0.96 * 3 * d))
for d in (43, 48, 145, 155):
    print("option %d m: shaft %.2f vs incline %.2f lakh" % (d, 2.64 * d + 34.8, 2.88 * d))
