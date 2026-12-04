# GATE 2012 MN Q50-51: annual target and shovel bucket size
target, hrs, cyc, rho, swing, fill, util, days, shifts = 10000.0, 6.0, 106.0, 2.4, 0.91, 0.64, 0.83, 300, 3
annual = target * shifts * days
print("annual target =", annual / 1e6, "Mte")
cycles = cyc * hrs * util * swing
per_cycle_t = target / cycles
bank_m3 = per_cycle_t / rho
bucket = bank_m3 / fill
print("effective cycles/shift =", round(cycles, 3), "; t per cycle =", round(per_cycle_t, 4), "; bank m3 per cycle =", round(bank_m3, 4))
print("bucket size =", round(bucket, 3), "m3")
print("mistake: ignore utilisation:", round(bucket * util, 3), "; ignore swing factor:", round(bucket * swing, 3), "; ignore fill factor:", round(bank_m3, 3))
print("annual target x swing factor =", round(annual * swing / 1e6, 3), "; x fill factor =", round(annual * fill / 1e6, 3))
print("fill factor multiplied instead of divided:", round(bank_m3 * fill, 3), "; utilisation applied twice the wrong way:", round(bucket * util * util, 3))
