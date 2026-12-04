# GATE 2013 MN Q35: belt speed needed to carry the bucket wheel excavator output
n_b, vb, rpm, ff = 20, 0.5, 5, 0.8
B = 1.2
Q_min = n_b * vb * rpm * ff          # m3/min
Q = Q_min / 60                       # m3/s
A = 0.1 * B ** 2
v = Q / A
print(f"BWE output = {Q_min:.2f} m3/min = {Q:.5f} m3/s")
print(f"belt load area = {A:.4f} m2")
print(f"minimum belt speed = {v:.4f} m/s -> {v:.2f}")
print(f"mistake (no fill factor): {n_b*vb*rpm/60/A:.4f}")
print(f"mistake (fill factor applied twice): {v*ff:.4f}")
