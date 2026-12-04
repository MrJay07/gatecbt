# GATE 2015 MN Q64: face OMS of a longwall
L, web, h, sg = 120.0, 0.6, 2.0, 1.4
cuts, shifts, men = 4, 3, 20
per_cut = L * web * h * sg
per_shift = per_cut * cuts / shifts
oms = per_shift / men
print("coal per cut, t =", per_cut)
print("coal per shift, t =", per_shift)
print("face OMS, t =", round(oms, 4))
print("mistake - 4 cuts per shift:", round(per_cut * cuts / men, 4))
print("check - daily output / man-shifts (20 x 3):", round(per_cut * cuts / (men * shifts), 4))
print("mistake - forgetting SG:", round(L * web * h * cuts / shifts / men, 4))
