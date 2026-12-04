# GATE 2010 MN Q4: centroid of a triangular plate with vertices (-2,1), (3,4), (-4,-8)
pts = [(-2, 1), (3, 4), (-4, -8)]
sx = sum(p[0] for p in pts)
sy = sum(p[1] for p in pts)
print("sum x =", sx, "; sum y =", sy)
print("centroid =", (sx / 3, sy / 3))
print("sum without dividing by 3 =", (sx, sy))
