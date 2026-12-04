# GATE 2018 MN Q39: LHDs required in sublevel stope
import math
vol = 20 * 6 * 9                  # m3 blasted per shift
trips = vol / 5.0
trips_per_lhd = 6 * 60 / 5.0
n = trips / trips_per_lhd
print("volume =", vol, "m3 ; trips =", trips, " ; trips per LHD per shift =", trips_per_lhd, " ; LHDs =", n, "->", math.ceil(n - 1e-9))
print("mistake one ring only (3 m):", 20*6*3/5/trips_per_lhd)
