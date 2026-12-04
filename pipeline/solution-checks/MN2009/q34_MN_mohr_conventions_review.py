"""MN2009 Q34 review: which option each sign convention produces.
Element read from the figure (MPa): horizontal plane H carries 8 compressive, shear on the top face
to the right and on the bottom face to the left (clockwise couple); vertical plane V carries 4
compressive, shear up on the right face and down on the left face (anticlockwise couple)."""
import math

def moment(r, f):  # z-component of r x f; > 0 anticlockwise
    return r[0] * f[1] - r[1] * f[0]

a = 1.0
mH = moment((0, a), (2, 0)) + moment((0, -a), (-2, 0))   # top right, bottom left
mV = moment((a, 0), (0, 2)) + moment((-a, 0), (0, -2))   # right up, left down
print(f"couple of shear on H = {mH:+.0f} ({'clockwise' if mH < 0 else 'anticlockwise'})")
print(f"couple of shear on V = {mV:+.0f} ({'clockwise' if mV < 0 else 'anticlockwise'})")

# option layouts: (H position, V position) as (left/right, up/down)
options = {"A": (("R", "up"), ("L", "down")), "B": (("L", "down"), ("R", "up")),
           "C": (("L", "up"), ("R", "down")), "D": (("R", "down"), ("L", "up"))}
for normal in ("tension +", "compression +"):
    sH, sV = (-8, -4) if normal == "tension +" else (8, 4)
    for shear in ("clockwise plotted up (the printed note, tau axis up)", "clockwise plotted down"):
        tH = 2 if mH < 0 else -2
        tV = 2 if mV < 0 else -2
        if shear.startswith("clockwise plotted down"):
            tH, tV = -tH, -tV
        h = ("L" if sH < sV else "R", "up" if tH > 0 else "down")
        v = ("L" if sV < sH else "R", "up" if tV > 0 else "down")
        opt = [k for k, lay in options.items() if lay == (h, v)]
        print(f"{normal:14s} | {shear:52s} -> H=({sH},{tH:+d}) V=({sV},{tV:+d}) -> option {opt}")
c = (-8 + -4) / 2
r = math.hypot(2, 2)
print(f"circle (tension +): centre {c:.1f}, radius {r:.4f}, sigma from {c - r:.4f} to {c + r:.4f} (left of tau axis)")
