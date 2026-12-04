# GATE 2024 MN Q64 (review): CM and two shuttle cars; bucket filled by volume, so the swell factor applies
web_vol = 5.0 * 3.0 * 0.6          # m3 in situ per web
gamma, swell = 1.4, 1.2             # t/m3 in situ, swell factor
webs = 6 * 60 / 9                   # web cuts per 6 h shift
coal_t = webs * web_vol * gamma     # t cut per shift (in situ mass)
loose_vol = webs * web_vol * swell  # m3 of broken coal per shift
bucket_vol = 10 / gamma             # m3: 10 t rated capacity expressed as a volume of solid coal
per_trip_loose = bucket_vol * 0.9   # m3 of broken coal carried per trip
trips = loose_vol / per_trip_loose
per_trip_t = per_trip_loose / swell * gamma
print(f"web volume = {web_vol} m3, webs/shift = {webs}, coal = {coal_t:.2f} t, broken volume = {loose_vol:.2f} m3")
print(f"bucket volume = {bucket_vol:.4f} m3, broken coal per trip = {per_trip_loose:.4f} m3 = {per_trip_t:.4f} t in situ")
print(f"trips = {trips:.4f}, per car = {trips/2:.4f}")
busy = trips / 2 * 6
print(f"busy time per car = {busy:.2f} min, non-working time = {360 - busy:.2f} min")
import math
tr_int = math.ceil(trips / 2)
print(f"whole trips per car = {tr_int}, non-working time = {360 - tr_int*6:.2f} min")
# swell factor ignored (mass basis)
t2 = coal_t / 9
print(f"mass basis (swell ignored): trips = {t2:.1f}, non-working = {360 - t2/2*6:.2f} min")
print(f"fill factor ignored: non-working = {360 - loose_vol/bucket_vol/2*6:.2f} min")
