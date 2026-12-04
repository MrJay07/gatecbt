# GATE 2010 MN Q53: OMS = daily output / manshifts per day (linked to Q52)
per_day = 150.0 * 3.0 * 0.5 * 1.4 * 2 * 3
manshifts = 40 * 3
print("daily output =", per_day, "t; manshifts =", manshifts, "; OMS =", per_day / manshifts, "t")
print("per-shift output / 120 =", per_day / 3 / manshifts, "; daily output / 40 =", per_day / 40)
