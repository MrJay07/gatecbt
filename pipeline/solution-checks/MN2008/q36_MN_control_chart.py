# GATE 2008 MN Q36: count group averages outside control limits
UCL, LCL = 49.0, 41.0
x = [42, 43, 40, 50, 49.5]
above = [v for v in x if v > UCL]
below = [v for v in x if v < LCL]
print("above UCL:", above, " below LCL:", below)
print("total out =", len(above) + len(below), "of", len(x), "; allowed <= 2")
