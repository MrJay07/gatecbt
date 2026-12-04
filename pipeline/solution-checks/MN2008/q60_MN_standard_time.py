# GATE 2008 MN Q60: local mean time -> standard time
lon_local = 75 + 30 / 60      # deg E
lon_std = 82 + 30 / 60        # deg E
lmt_min = 8 * 60 + 45
dlon = lon_std - lon_local
dt = dlon * 4                  # 4 min of time per degree of longitude
std = lmt_min + dt             # standard meridian lies to the east, so its time is ahead
print(f"difference in longitude = {dlon} deg -> {dt} min")
print(f"standard time = {int(std // 60)} h {int(std % 60)} min")
wrong = lmt_min - dt
print(f"(subtracting instead) = {int(wrong // 60)} h {int(wrong % 60)} min")
