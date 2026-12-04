# GATE 2011 GA Q61 - solve (2y+1)/(y+2) < 1
import numpy as np
ys = np.round(np.arange(-10, 10, 0.001), 3)
ok = [y for y in ys if y != -2 and (2 * y + 1) / (y + 2) < 1]
print("solution set spans", min(ok), "to", max(ok), "; count", len(ok))
for y in (-2.5, -1.999, 0, 0.999, 1.0, 1.5):
    print(y, (2 * y + 1) / (y + 2) if y != -2 else None)
