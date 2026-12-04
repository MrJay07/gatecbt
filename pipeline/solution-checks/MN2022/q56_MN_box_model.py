# GATE 2022 MN Q56 - box model steady-state concentration
Qm = 1.0          # kg/s
u, W, H = 4.0, 20e3, 100.0
C = Qm / (u * W * H)            # kg/m3
print("ventilation flow u*W*H = %.3e m3/s" % (u * W * H))
print("C = %.4e kg/m3 = %.2f ug/m3 -> %.1f" % (C, C * 1e9, C * 1e9))
print("mistake: 40 km side -> %.1f ug/m3" % (Qm / (u * 40e3 * H) * 1e9))
