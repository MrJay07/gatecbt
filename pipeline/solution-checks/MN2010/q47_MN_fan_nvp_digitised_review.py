# GATE 2010 MN Q47 (review): independent digitisation of the fan and mine curves, then the NVP-assisted point.
# Axis calibration from the tick-label centres on MN2010-MN-Q47-1.webp: Q = 0 at x = 497.5, 5.405 px per m3/s;
# p = 0 at y = 637.5, 0.418 px per Pa. Points below were traced from dark pixels along columns/rows.
import numpy as np
fan = [(1.4, 804), (9.7, 789), (20.8, 757), (29.1, 714), (40.2, 634), (48.6, 559), (51.4, 528), (54.1, 499),
       (58.5, 441), (60.7, 413), (62.5, 384), (64.2, 355), (66.0, 327), (67.5, 298), (70.8, 233), (73.5, 169), (79.5, 0)]
mine = [(12.5, 43), (20.8, 91), (29.1, 151), (40.2, 258), (48.6, 361), (51.3, 403), (53.7, 441), (58.5, 528),
        (59.7, 556), (61.1, 585), (62.5, 614), (63.8, 642), (65.9, 700), (67.8, 757), (70.1, 843)]
fq, fp = map(np.array, zip(*fan)); mq, mp = map(np.array, zip(*mine))
Q = np.linspace(45, 72, 27001)
pf = np.interp(Q, fq, fp); pm = np.interp(Q, mq, mp)
i0 = np.argmin(abs(pf - pm))
print(f"present operating point: Q = {Q[i0]:.1f} m3/s, p = {pf[i0]:.0f} Pa, R = {pf[i0] / Q[i0] ** 2:.4f}")
i1 = np.argmin(abs(pf + 200 - pm))
print(f"assisting NVP 200 Pa (drawn mine curve): Q = {Q[i1]:.1f} m3/s, fan = {pf[i1]:.0f} Pa, fan + NVP = {pf[i1] + 200:.0f} Pa")
R = pf[i0] / Q[i0] ** 2
i2 = np.argmin(abs(pf + 200 - R * Q ** 2))
print(f"assisting NVP 200 Pa (square law through the present point): Q = {Q[i2]:.1f} m3/s, fan = {pf[i2]:.0f} Pa, fan + NVP = {pf[i2] + 200:.0f} Pa")
i3 = np.argmin(abs(pf - 200 - pm))
print(f"opposing NVP 200 Pa: Q = {Q[i3]:.1f} m3/s, fan = {pf[i3]:.0f} Pa")
for q in (55, 63, 68):
    print(f"fan curve at {q} m3/s: {np.interp(q, fq, fp):.0f} Pa; mine curve: {np.interp(q, mq, mp):.0f} Pa")
