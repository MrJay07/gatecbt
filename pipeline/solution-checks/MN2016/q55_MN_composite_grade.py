# GATE 2016 MN Q55 - length-weighted composite between 10 m and 20 m depth
layers = [(0, 14, 25.0), (14, 32, 35.0)]
top, bot = 10, 20
num = den = 0.0
for a, b, gr in layers:
    l = max(0, min(b, bot) - max(a, top))
    num += l * gr; den += l
    print("layer %d-%d m: %.1f m at %.1f%%" % (a, b, l, gr))
print("composite = %.4f %%" % (num / den))
print("mistakes: simple mean %.2f; whole-hole weighted %.4f" % ((25 + 35) / 2, (14 * 25 + 18 * 35) / 32))
