# GATE 2008 MN Q59: moments of four forces along the sides of a square frame (side a, not given)
# A=(0,0), B=(a,0), C=(a,a), D=(0,a).  Clockwise positive.
# Forces read from figure: 2 N along AB (A->B, +x), 5 N along CB (C->B, -y),
# 4 N along DC pointing to D (-x), 3 N along AD (A->D, +y).
def moments(a):
    forces = [  # (point on line of action, Fx, Fy, label)
        ((0, 0), 2, 0, "2 N on AB"),
        ((a, 0), 0, -5, "5 N on BC"),
        ((0, a), -4, 0, "4 N on CD"),
        ((0, 0), 0, 3, "3 N on AD"),
    ]
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a)}
    out = {}
    for name, (px, py) in pts.items():
        tot = 0.0
        parts = []
        for (x, y), fx, fy, lab in forces:
            ccw = (x - px) * fy - (y - py) * fx
            cw = -ccw
            tot += cw
            parts.append(f"{lab}: {cw:+.1f}")
        out[name] = (tot, parts)
    return out

for a in (1, 2, 3, 5, 8):
    m = moments(a)
    print(f"side a = {a} m: " + ", ".join(f"M_{k} = {v[0]:+.1f}" for k, v in m.items()))
m = moments(1)
print("unit side, about A:", m["A"][1])
print("unit side, about D:", m["D"][1])
print("resultant force (Fx, Fy) =", (2 - 4, 3 - 5))
