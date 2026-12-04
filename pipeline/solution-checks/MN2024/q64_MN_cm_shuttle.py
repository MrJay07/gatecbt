# GATE 2024 MN Q64: idle time per shuttle car in a CM panel
w, h, web, tcut = 5.0, 3.0, 0.6, 9.0
dens, swell = 1.4, 1.2
cap, ff, ncar, tcyc = 10.0, 0.9, 2, 6.0
shift = 6 * 60
t_web = w * h * web * dens
cuts = shift / tcut
coal = cuts * t_web
load = cap * ff
trips = coal / load
per_car = trips / ncar
busy = per_car * tcyc
idle = shift - busy
print(f"coal per web = {t_web:.3f} t, web cuts per shift = {cuts:.1f}, coal per shift = {coal:.2f} t")
print(f"load per trip = {load} t, trips = {trips:.3f}, per car = {per_car:.3f}")
print(f"busy time per car = {busy:.3f} min, idle time = {idle:.4f} min -> {idle:.2f}")
# common mistakes
trips2 = coal / cap
print(f"mistake (fill factor ignored): idle = {shift - trips2/ncar*tcyc:.2f}")
coal3 = cuts * t_web * swell
print(f"mistake (tonnage multiplied by swell): idle = {shift - coal3/load/ncar*tcyc:.2f}")
print(f"mistake (all trips on one car): idle = {shift - trips*tcyc:.2f}")
