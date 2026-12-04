# GATE 2025 MN Q48 - direct rope haulage: minimum power to raise loaded set (no friction, no rope mass)
import math
out = 24.0            # t/h
L, v = 610.0, 1.694   # m, m/s
cap, tare = 1.0, 0.5  # t
tc = 3.0              # min change-over
g = 10.0
t_trip = L / v / 60
print("one-way travel time (min) =", round(t_trip, 4))
cycle = 2 * t_trip + tc
print("cycle (min) = 2 x travel + change-over =", round(cycle, 4), " (taken as 15)")
trips = 60 / 15.0
per_trip = out / trips
ncars = math.ceil(per_trip / cap)
m = ncars * (cap + tare)
sin_t = 1 / 12
F = m * 1000 * g * sin_t
P = F * v / 1000
print("trips/h =", trips, " load per trip (t) =", per_trip, " cars =", ncars, " gross mass (t) =", m)
print("pull F = m g sin(theta) (N) =", F)
print("power (kW) =", round(P, 4))
tan_s = math.sin(math.atan(1 / 12))
print("if 1 in 12 taken as tan: sin =", round(tan_s, 5), " P =", round(m * 1000 * g * tan_s * v / 1000, 4))
# alternatives on cycle time
c18 = 2 * 6 + 2 * tc
pt18 = out / (60 / c18)
print("cycle 18 min: load/trip =", pt18, " cars =", math.ceil(pt18), " P(7.2 t) =", round(pt18 * 1.5 * 1000 * g * sin_t * v / 1000, 4), " P(8 cars) =", round(8 * 1.5 * 1000 * g * sin_t * v / 1000, 4))
print("mistake: payload only (6 t):", round(6 * 1000 * g * sin_t * v / 1000, 4))
