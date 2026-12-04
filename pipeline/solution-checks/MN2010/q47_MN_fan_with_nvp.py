# GATE 2010 MN Q47: fan + system curves digitised from the figure; NVP of 200 Pa assists the fan.
# Pixel calibration of the scanned figure: Q = (x - 493)/5.425 m3/s ; p = (636 - y)/0.42 Pa
# Points below were read column-by-column from the scan (centre of the drawn line).
fan_px = [(500, 301.5), (600, 319), (650, 336), (700, 363), (750, 397), (780, 421), (800, 437.5),
          (820, 459), (830, 470), (840, 483), (860, 509), (880, 540), (900, 577), (920, 630)]
sys_px = [(520, 634.5), (600, 604.5), (650, 578), (700, 543), (760, 486), (800, 437.5),
          (820, 406), (830, 391), (840, 373), (860, 331)]
cal = lambda x, y: ((x - 493) / 5.425, (636 - y) / 0.42)
fan = [cal(*p) for p in fan_px]
sysc = [cal(*p) for p in sys_px]
def interp(curve, q):
    for (q1, p1), (q2, p2) in zip(curve, curve[1:]):
        if q1 <= q <= q2:
            return p1 + (p2 - p1) * (q - q1) / (q2 - q1)
    raise ValueError(q)
# original operating point: fan = system
lo, hi = 50.0, 62.0
for _ in range(60):
    m = (lo + hi) / 2
    if interp(fan, m) - interp(sysc, m) > 0: lo = m
    else: hi = m
q0 = lo; p0 = interp(fan, q0)
print(f"original operating point: Q = {q0:.1f} m3/s, p = {p0:.0f} Pa, R = p/Q^2 = {p0/q0**2:.4f}")
# with NVP assisting: fan pressure + 200 = system resistance pressure
lo, hi = 56.0, 66.0
for _ in range(60):
    m = (lo + hi) / 2
    if interp(fan, m) + 200 - interp(sysc, m) > 0: lo = m
    else: hi = m
q1 = lo
print(f"with NVP: Q = {q1:.1f} m3/s, fan pressure = {interp(fan, q1):.0f} Pa, mine resistance pressure = {interp(sysc, q1):.0f} Pa")
R = p0 / q0 ** 2
print("check option D with square law: R*63^2 =", round(R * 63 ** 2), "Pa = fan 400 + NVP 200 approx; fan curve at 63 =", round(interp(fan, 63)), "Pa")
for q in (55, 63, 68):
    print(f"fan curve at Q = {q}: {interp(fan, q):.0f} Pa")
