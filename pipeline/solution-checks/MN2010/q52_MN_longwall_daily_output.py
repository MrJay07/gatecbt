# GATE 2010 MN Q52: longwall face 150 m, height 3.0 m, web 0.5 m, 1.4 t/m3, 2 cuts/shift, 3 shifts/day
per_cut = 150.0 * 3.0 * 0.5 * 1.4
per_shift = 2 * per_cut
per_day = 3 * per_shift
print("per cut =", per_cut, "t; per shift =", per_shift, "t; per day =", per_day, "t")
print("one cut per shift: ", 3 * per_cut, "t/day")
