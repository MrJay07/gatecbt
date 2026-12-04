# GATE 2015 MN GA Q9: right angle at P, PR parallel to x-axis, -4<=x<=5, 6<=y<=16 (integers)
xs = range(-4, 6)
ys = range(6, 17)
nx, ny = len(xs), len(ys)
print("integer x values:", nx, "; integer y values:", ny)
formula = nx * ny * (nx - 1) * (ny - 1)
print("P choices:", nx * ny, "R choices:", nx - 1, "Q choices:", ny - 1, "total:", formula)
# brute force: P=(px,py); R=(rx,py), rx!=px; Q=(px,qy), qy!=py
count = 0
for px in xs:
    for py in ys:
        for rx in xs:
            if rx == px:
                continue
            for qy in ys:
                if qy == py:
                    continue
                count += 1
print("brute force count:", count)
