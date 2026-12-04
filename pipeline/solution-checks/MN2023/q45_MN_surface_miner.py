# Q45: surface-miner production (in-situ volume)
W, dcut, v, L, t_turn, t_ex, C = 3.0, 0.20, 25.0, 500.0, 2.0, 0.5, 15.0
vol_pass = W * dcut * L
t_cut = L / v
trucks = vol_pass / C
cycle = t_cut + trucks * t_ex + t_turn
P = vol_pass / cycle * 60
print("volume per pass =", vol_pass, "m3; cutting time =", t_cut, "min; trucks per pass =", trucks)
print("time per pass =", cycle, "min")
print("production =", round(P, 2), "m3/h ->", f"{P:.1f}")
print("ignoring truck exchange:", round(vol_pass / (t_cut + t_turn) * 60, 1))
print("ignoring turning:", round(vol_pass / (t_cut + trucks * t_ex) * 60, 1))
print("pure cutting rate:", W * dcut * v * 60)
print("19 exchanges per pass:", round(vol_pass / (t_cut + 19 * t_ex + t_turn) * 60, 1))
