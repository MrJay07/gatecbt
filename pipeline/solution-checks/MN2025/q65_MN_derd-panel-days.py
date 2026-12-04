# GATE 2025 MN Q65 - days to extract a longwall panel with uni-directional DERD shearer
D, h = 1.4, 2.4
L_panel, face = 1200.0, 200.0
web = 0.6
v_cut, v_ret = 5.0, 10.0   # m/min
delay = 2.0                # h per cut
shift_h = 2 * 8.0
print("two drums cover", 2 * D, "m >= seam", h, "m -> one pass takes full height")
n_cuts = L_panel / web
t_cut = face / v_cut / 60 + face / v_ret / 60
t_cycle = t_cut + delay
days = n_cuts * t_cycle / shift_h
print("cuts =", n_cuts, " cutting+return per cut (h) =", t_cut, " cycle (h) =", t_cycle)
print("total hours =", n_cuts * t_cycle, " days =", days)
print("with 1999 delays (no delay after last cut):", (n_cuts * t_cut + (n_cuts - 1) * delay) / shift_h)
print("mistake: bi-directional (no empty return):", n_cuts * (face / v_cut / 60 + delay) / shift_h)
print("mistake: ignoring delay:", n_cuts * t_cut / shift_h)
print("mistake: whole cycles per day only (5/day):", n_cuts / int(shift_h // t_cycle))
