# GATE 2022 MN GA Q7: 2x-1>7 and 2x-9<1
lo = (7 + 1) / 2   # x > 4
hi = (1 + 9) / 2   # x < 5
print("x >", lo, "and x <", hi)
for x in (-5, -4, 0, 4, 4.5, 5, 6):
    print(x, 2 * x - 1 > 7 and 2 * x - 9 < 1)
