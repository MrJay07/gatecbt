# GATE 2022 MN Q33 - modified Lauffer (Bieniawski) chart: stand-up time ratio RMR 60 vs RMR 40 at 4 m span.
# Reads the printed chart from the snapshot: fits each RMR iso-line near the 4 m line and
# converts pixel x to log10(time) with the chart's own grid lines.
import numpy as np
from PIL import Image

IMG = r"C:/Users/krash/OneDrive/Desktop/gate-mn-cbt/public/bank/MN2022/MN2022-MN-Q33-1.webp"
a = np.array(Image.open(IMG).convert("L")).astype(float)
ROW4 = 576  # thick horizontal line = 4 m span

def line_x_at(row_target, x_guess_lo, x_guess_hi):
    rows, xs = [], []
    for r in list(range(546, 572)) + list(range(581, 608)):
        seg = a[r, x_guess_lo:x_guess_hi]
        dark = [x_guess_lo + i for i, v in enumerate(seg) if v < 110]
        # keep the cluster belonging to the diagonal (exclude the vertical grid line near 501)
        dark = [d for d in dark if abs(d - 501.5) > 1.6] if x_guess_lo < 501 < x_guess_hi else dark
        if dark:
            rows.append(r); xs.append(np.mean(dark))
    p = np.polyfit(rows, xs, 1)
    return np.polyval(p, row_target)

x40 = line_x_at(ROW4, 450, 501)
x60 = line_x_at(ROW4, 675, 725)
print("pixel x of RMR40 line at 4 m: %.1f" % x40)
print("pixel x of RMR60 line at 4 m: %.1f" % x60)

# Calibration 1: decade grid lines (pixel x of 10^0, 10^1, 10^2, 10^3)
dec = {0: 369.5, 1: 501.5, 2: 628.0, 3: 750.5}
def t_decade(x, d0):
    return 10 ** (d0 + (x - dec[d0]) / (dec[d0 + 1] - dec[d0]))
t40_a, t60_a = t_decade(x40, 0), t_decade(x60, 2)
print("decade interpolation: t40 = %.2f h, t60 = %.1f h, ratio = %.2f" % (t40_a, t60_a, t60_a / t40_a))

# Calibration 2: printed minor grid lines nearest each crossing (6 h at 469, 7 h at 477; 300 h at 683, 400 h at 700)
def t_minor(x, x1, v1, x2, v2):
    l1, l2 = np.log10(v1), np.log10(v2)
    return 10 ** (l1 + (x - x1) / (x2 - x1) * (l2 - l1))
t40_b = t_minor(x40, 469, 6, 477, 7)
t60_b = t_minor(x60, 683, 300, 700, 400)
print("minor-grid interpolation: t40 = %.2f h, t60 = %.1f h, ratio = %.2f" % (t40_b, t60_b, t60_b / t40_b))

# Rounded chart readings used in the solution
t40, t60 = 7.0, 400.0
print("chart readings used: t40 = %.0f h, t60 = %.0f h, factor = %.4f -> %.2f" % (t40, t60, t60 / t40, t60 / t40))

# Common mistake: reading where the RMR lines end on the lower boundary curve (pixel x read from a 3x zoom:
# RMR 40 end at x = 586.7, RMR 60 end at x = 748.3)
tl40 = t_decade(586.7, 1); tl60 = t_decade(748.3, 2)
print("lower-curve end points: t40 = %.1f h, t60 = %.0f h, ratio = %.1f" % (tl40, tl60, tl60 / tl40))
