# GATE 2018 MN Q14: classify each temperature profile by comparing the slopes read from the figure.
# Pixel endpoints read from the snapshot (x = T increasing right, y = height increasing up after flipping sign).
# Lapse rate is proportional to dT/dz along the line; ELR > ALR (line flatter than the dotted one) = superadiabatic.
def lapse(p, q):          # temperature drop per unit height (pixels), for a segment going upward
    (x1, y1), (x2, y2) = p, q
    return -(x2 - x1) / (y1 - y2)   # y is downward in image coords

panels = {
    "A lower": ((355, 480), (262, 320), (355, 480), (255, 250)),
    "A upper": ((262, 320), (300, 135), None, None),
    "B lower": ((955, 495), (1000, 350), None, None),
    "B upper": ((1000, 350), (890, 262), (1010, 495), (865, 275)),
    "C":       ((385, 965), (330, 740), (385, 965), (252, 730)),
    "D":       ((985, 968), (862, 820), (985, 968), (893, 725)),
}
for name, (e1, e2, a1, a2) in panels.items():
    elr = lapse(e1, e2)
    if a1 is None:
        kind = "inversion (temperature rises with height)" if elr < 0 else "-"
        print(f"{name:8s}: ELR = {elr:+.3f}  -> {kind}")
        continue
    alr = lapse(a1, a2)
    kind = "superadiabatic (unstable)" if elr > alr else "subadiabatic (stable)"
    print(f"{name:8s}: ELR = {elr:+.3f}, ALR = {alr:+.3f}, ELR/ALR = {elr/alr:.2f} -> {kind}")
