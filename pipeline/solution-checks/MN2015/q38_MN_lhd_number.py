# GATE 2015 MN Q38: number of shuttle cars / LHDs to match a continuous miner
import math
prod = 30.0            # t/h
cap_m3, sg = 0.9, 1.4
dist, v, fixed = 60.0, 0.5, 40.0
payload = cap_m3 * sg
cycle = 2 * dist / v + fixed
trips_per_h = 3600 / cycle
cap_per_unit = payload * trips_per_h
n = prod / cap_per_unit
print("payload, t =", payload)
print("cycle time, s =", cycle)
print("trips per hour per unit =", round(trips_per_h, 4))
print("output per unit, t/h =", round(cap_per_unit, 4))
print("units needed =", round(n, 4), "-> round up to", math.ceil(n))
print("one-way travel only: units =", round(prod / (payload * 3600 / (dist / v + fixed)), 4))
