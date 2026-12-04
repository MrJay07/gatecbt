# GATE 2013 MN Q33: reserve estimation by the triangular method (alumina tonnage)
pts = {1: (0, 300, 35), 2: (200, 300, 40), 3: (0, 0, 39), 4: (200, 0, 47), 5: (500, 0, 42)}
tris = [(1, 2, 3), (2, 3, 4), (2, 4, 5)]
t, rho = 10.0, 2.2  # thickness m, density t/m3

def area(a, b, c):
    (x1, y1, _), (x2, y2, _), (x3, y3, _) = pts[a], pts[b], pts[c]
    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2

tot_ore = tot_al = 0
for tr in tris:
    A = area(*tr)
    g = sum(pts[i][2] for i in tr) / 3
    ore = A * t * rho
    al = ore * g / 100
    tot_ore += ore; tot_al += al
    print(f"triangle {tr}: area={A:.0f} m2, grade={g:.4f} %, ore={ore:.0f} t, alumina={al:.0f} t")
print(f"total ore = {tot_ore:.0f} t = {tot_ore/1e6:.4f} Mt")
print(f"total alumina = {tot_al:.0f} t = {tot_al/1e6:.4f} Mt")
print(f"mean grade = {100*tot_al/tot_ore:.4f} %")
# common mistakes
g5 = sum(p[2] for p in pts.values()) / 5
print(f"mistake: simple mean of 5 samples {g5:.2f}% -> {tot_ore*g5/100/1e6:.4f} Mt")
g3 = (38 + 42 + 43) / 3
print(f"mistake: unweighted mean of triangle grades {g3:.4f}% -> {tot_ore*g3/100/1e6:.4f} Mt")
