# GATE 2018 MN Q3: whole-circle bearing (azimuth) 330 deg -> quadrant bearing
wcb = 330
if wcb <= 90:
    qb = f"N{wcb}E"
elif wcb <= 180:
    qb = f"S{180 - wcb}E"
elif wcb <= 270:
    qb = f"S{wcb - 180}W"
else:
    qb = f"N{360 - wcb}W"
print("WCB", wcb, "-> quadrant bearing", qb)
