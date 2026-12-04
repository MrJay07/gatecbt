# GATE 2018 MN Q14 (review): independent re-measurement of the lapse-rate lines in all four panels.
# Scans the question snapshot row by row and finds the dark pixels of the bold (ELR) and dotted (ALR) lines.
# On a T-z plot the lapse rate is the drop of T per unit height: here the shift of x (T to the right)
# per pixel of height. ELR > ALR = superadiabatic; ELR < 0 (T rises with height) = inversion.
import os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
im = Image.open(os.path.join(ROOT, "public", "bank", "MN2018", "MN2018-MN-Q14-1.webp")).convert("L")
px = im.load()


def dark(y, x0, x1):
    groups = []
    for x in range(x0, x1):
        if px[x, y] < 128:
            if groups and x - groups[-1][-1] <= 2:
                groups[-1].append(x)
            else:
                groups.append([x])
    return [sum(g) / len(g) for g in groups]


def lapse(x0, x1, y_up, i_up, y_dn, i_dn):
    """Temperature drop per unit height between an upper row and a lower row (image y grows downward)."""
    a, b = dark(y_up, x0, x1)[i_up], dark(y_dn, x0, x1)[i_dn]
    return (b - a) / (y_dn - y_up)


# segment: (x-range, upper row, index of the line in that row, lower row, index in that row)
segs = {
    "A lower ELR": ((250, 370), 340, 0, 450, 0),
    "A lower ALR": ((250, 370), 340, 1, 450, 1),
    "A upper ELR": ((250, 370), 200, 0, 260, 0),
    "B lower ELR": ((860, 1020), 400, 1, 450, 0),
    "B upper ELR": ((860, 1020), 280, 1, 320, 1),
    "B upper ALR": ((860, 1020), 280, 0, 320, 0),
    "C ELR": ((255, 420), 760, 1, 940, 1),
    "C ALR": ((255, 420), 760, 0, 940, 0),
    "D ELR": ((865, 1000), 830, 0, 940, 0),
    "D ALR": ((865, 1000), 830, 1, 940, 1),
}
v = {k: lapse(*s[0], *s[1:]) for k, s in segs.items()}
for k, val in v.items():
    print(f"{k:12s}: {val:+.3f}" + ("  (negative: inversion)" if val < 0 else ""))
for p, e, a in [("A lower", "A lower ELR", "A lower ALR"), ("B upper", "B upper ELR", "B upper ALR"), ("C", "C ELR", "C ALR"), ("D", "D ELR", "D ALR")]:
    r = v[e] / v[a]
    print(f"{p:8s}: ELR/ALR = {r:.2f} -> {'superadiabatic (unstable)' if r > 1 else 'subadiabatic (stable)'}")
