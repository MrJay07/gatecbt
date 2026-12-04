# GATE 2014 MN Q16: one-sided limits of |x|/x at 0
for h in (1e-1, 1e-3, 1e-6):
    print("x = +%g: %g   x = -%g: %g" % (h, abs(h) / h, h, abs(-h) / (-h)))
print("right limit = 1, left limit = -1 -> limit does not exist")
