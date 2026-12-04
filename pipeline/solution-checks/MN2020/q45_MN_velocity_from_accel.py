# GATE 2020 MN Q45: v when a = 6 - t/4 becomes zero, starting from rest
t0 = 6*4
v = 6*t0 - t0**2/8
# numeric integration check
n = 100000; h = t0/n
vn = sum((6 - (i+0.5)*h/4)*h for i in range(n))
print("t at a = 0:", t0, "s; v =", v, "cm/s; numeric =", round(vn, 6), f"-> {v:.1f}")
print("mistake, v = a_max * t:", 6*t0, "; using t^2/4:", 6*t0 - t0**2/4)
