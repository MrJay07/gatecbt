# Q23 (MN2017): longwall shearer, unidirectional cutting: one web per cycle
L, h, w, rho = 150.0, 3.5, 0.76, 1.4
cycle_min = 40.0
per_cycle = L * h * w * rho
per_hour = per_cycle * 60 / cycle_min
print(f"coal per cycle = 150 x 3.5 x 0.76 x 1.4 = {per_cycle:.2f} t")
print(f"cycles per hour = 60/40 = {60/cycle_min:.2f}")
print(f"hourly production = {per_hour:.2f} t")
print(f"mistake (two webs per cycle, bidirectional) = {2*per_hour:.2f} t")
print(f"mistake (one cycle per hour) = {per_cycle:.2f} t")
